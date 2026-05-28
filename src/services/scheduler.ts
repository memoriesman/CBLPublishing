import { pool } from '../server.js';

export async function recordReviewEvent(
  userId: number,
  knowledgeItemId: string,
  quality: 0 | 1 | 2 | 3 | 4 | 5,
) {
  const { rows } = await pool.query(
    `SELECT * FROM review_schedule WHERE user_id = $1 AND knowledge_item_id = $2`,
    [userId, knowledgeItemId],
  );

  let interval = 1;
  let easiness = 2.5;
  let repetitions = 0;

  if (rows.length) {
    ({ interval, easiness, repetitions } = rows[0]);
  }

  easiness = easiness + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02));
  if (easiness < 1.3) easiness = 1.3;

  repetitions = quality < 3 ? 0 : repetitions + 1;

  if (repetitions <= 1) interval = 1;
  else if (repetitions === 2) interval = 6;
  else interval = Math.round(interval * easiness);

  const nextDueAt = new Date();
  nextDueAt.setDate(nextDueAt.getDate() + interval);

  await pool.query(
    `
    INSERT INTO review_schedule (user_id, knowledge_item_id, interval, easiness, repetitions, next_due_at)
    VALUES ($1, $2, $3, $4, $5, $6)
    ON CONFLICT (user_id, knowledge_item_id)
    DO UPDATE SET interval = $3, easiness = $4, repetitions = $5, next_due_at = $6
    `,
    [userId, knowledgeItemId, interval, easiness, repetitions, nextDueAt],
  );
}

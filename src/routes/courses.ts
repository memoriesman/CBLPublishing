import { Router } from 'express';
import { pool } from '../server.js';
import { authMiddleware } from '../middleware/auth.js';

const router = Router();

router.post('/', authMiddleware('instructor'), async (req, res) => {
  const { title, description, price, pedagogyTags } = req.body;
  const instructorId = (req as any).user.id;

  const result = await pool.query(
    `INSERT INTO courses (instructor_id, title, description, price, pedagogy_tags)
     VALUES ($1, $2, $3, $4, $5)
     RETURNING *`,
    [instructorId, title, description, price, pedagogyTags || []],
  );

  res.status(201).json(result.rows[0]);
});

router.get('/', async (_req, res) => {
  const result = await pool.query(
    `SELECT id, title, description, price, pedagogy_tags
     FROM courses
     WHERE visibility = 'public'`,
  );
  res.json(result.rows);
});

export default router;

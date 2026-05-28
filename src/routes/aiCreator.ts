import { Router } from 'express';
import { authMiddleware } from '../middleware/auth.js';
import { generateLessonOutline } from '../services/aiCreator.js';

const router = Router();

router.post('/lesson-outline', authMiddleware('instructor'), async (req, res) => {
  const { topic, gradeLevel, objectives } = req.body;
  const prompt = `Create a lesson on "${topic}" for grade ${gradeLevel}. Objectives: ${objectives.join(', ')}.`;

  const outline = await generateLessonOutline(prompt);
  res.json(outline);
});

export default router;

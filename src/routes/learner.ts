import { Router } from 'express';

const router = Router();

router.get('/pathway', async (_req, res) => {
  res.json([]);
});

router.get('/reviews/due', async (_req, res) => {
  res.json([]);
});

export default router;

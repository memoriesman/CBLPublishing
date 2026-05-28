import { Router } from 'express';

const router = Router();

router.post('/login', async (_req, res) => {
  res.json({ token: 'dev-token', refreshToken: 'dev-refresh-token' });
});

export default router;

import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import pg from 'pg';

import authRouter from './routes/auth.js';
import courseRouter from './routes/courses.js';
import learnerRouter from './routes/learner.js';
import aiCreatorRouter from './routes/aiCreator.js';

dotenv.config();

const { Pool } = pg;
const app = express();
app.use(cors());
app.use(express.json());

const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok' });
});

app.use('/api/auth', authRouter);
app.use('/api/courses', courseRouter);
app.use('/api/learner', learnerRouter);
app.use('/api/ai-creator', aiCreatorRouter);

const port = Number(process.env.PORT || 4000);
app.listen(port, () => {
  console.log(`Server running on port ${port}`);
});

export { pool };

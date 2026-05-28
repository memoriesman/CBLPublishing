import type { Request, Response, NextFunction } from 'express';

export function authMiddleware(_role?: 'instructor' | 'learner' | 'admin') {
  return (req: Request, _res: Response, next: NextFunction) => {
    const userIdHeader = req.header('x-user-id');
    (req as any).user = {
      id: userIdHeader ? Number(userIdHeader) : 1,
      role: req.header('x-user-role') || 'instructor',
    };
    next();
  };
}

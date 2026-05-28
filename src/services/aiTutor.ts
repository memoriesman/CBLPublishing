import axios from 'axios';

export async function tutorChat(history: { role: string; content: string }[]) {
  const systemPrompt = `
You are an AI tutor embedded in a mastery-based, research-informed platform.
You must:
- Support retrieval practice, explanation, and productive struggle.
- Use scaffolding and hints instead of giving full solutions.
- Encourage growth mindset with specific, actionable feedback.
- Align with concepts like formative assessment, spaced practice, and cognitive load theory.
Never complete graded work for the student.
`;

  const response = await axios.post(
    process.env.LLM_ENDPOINT!,
    {
      model: 'your-model-name',
      messages: [{ role: 'system', content: systemPrompt }, ...history],
    },
    { headers: { Authorization: `Bearer ${process.env.LLM_API_KEY}` } },
  );

  return response.data.choices[0].message.content;
}

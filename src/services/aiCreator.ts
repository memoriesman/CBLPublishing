import axios from 'axios';

export async function generateLessonOutline(prompt: string) {
  const systemPrompt = `
You are an AI course designer using research-based pedagogy.
Use concepts like mastery-based learning, spaced repetition, formative assessment,
cognitive load theory, and productive struggle.
Output JSON with sections:
objectives, prior_knowledge, explanation_steps, retrieval_practice, formative_checks.
`;

  const response = await axios.post(
    process.env.LLM_ENDPOINT!,
    {
      model: 'your-model-name',
      messages: [
        { role: 'system', content: systemPrompt },
        { role: 'user', content: prompt },
      ],
    },
    { headers: { Authorization: `Bearer ${process.env.LLM_API_KEY}` } },
  );

  const content = response.data.choices[0].message.content;
  return JSON.parse(content);
}

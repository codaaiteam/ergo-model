// Amazon Ergo through the OpenAI SDK for TypeScript.
//   npm install openai
//   ERGO_API_KEY=ergo_live_... npx tsx typescript_openai.ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env.ERGO_BASE_URL ?? "https://ergomodel.net/api/v1",
  apiKey: process.env.ERGO_API_KEY,
});

const response = await client.chat.completions.create({
  model: process.env.ERGO_MODEL ?? "ergo-1.0",
  // Ergo always reasons first; keep room for the answer after the reasoning.
  max_tokens: 2048,
  messages: [{ role: "user", content: "Give me three uses for a 1M-token context window." }],
});

console.log(response.choices[0].message.content);
console.log(response.usage);

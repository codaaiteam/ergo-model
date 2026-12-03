"""Streaming Amazon Ergo output with the OpenAI Python SDK."""
import os

from openai import OpenAI

client = OpenAI(
    base_url=os.environ.get("ERGO_BASE_URL", "https://ergomodel.net/api/v1"),
    api_key=os.environ["ERGO_API_KEY"],
)

stream = client.chat.completions.create(
    model=os.environ.get("ERGO_MODEL", "ergo-1.0"),
    max_tokens=2048,
    stream=True,
    messages=[{"role": "user", "content": "Explain tail recursion in three sentences."}],
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()

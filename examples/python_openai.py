"""Amazon Ergo through the OpenAI Python SDK.

    pip install openai
    export ERGO_API_KEY=ergo_live_...
    python python_openai.py
"""
import os

from openai import OpenAI

client = OpenAI(
    base_url=os.environ.get("ERGO_BASE_URL", "https://ergomodel.net/api/v1"),
    api_key=os.environ["ERGO_API_KEY"],
)

response = client.chat.completions.create(
    model=os.environ.get("ERGO_MODEL", "ergo-1.0"),
    # Ergo always reasons first; keep room for the answer after the reasoning.
    max_tokens=2048,
    messages=[{"role": "user", "content": "Summarize what a mixture-of-experts model is."}],
)

print(response.choices[0].message.content)
print(response.usage)

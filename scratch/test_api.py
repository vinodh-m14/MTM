from openai import OpenAI
import os

api_key = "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"
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

try:
    print("Testing OpenRouter API...")
    resp = client.chat.completions.create(
        model="openrouter/free",
        messages=[{"role": "user", "content": "say hi"}],
        timeout=10
    )
    print("Response:", resp.choices[0].message.content)
except Exception as e:
    print("Error:", e)

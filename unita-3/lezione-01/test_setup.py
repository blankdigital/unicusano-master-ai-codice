# test_setup.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
response = client.chat.completions.create(
    model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
    messages=[{"role": "user", "content": "Rispondi solo: setup OK"}]
)
print(f"Setup OK: {response.choices[0].message.content}")

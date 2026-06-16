# classify_email.py
"""Script chiamabile da n8n via CLI.
Input: testo email come argomento.
Output: JSON su stdout (n8n lo parsa automaticamente).
"""

import sys
import json
import os
from openai import OpenAI

def classify(email_text):
    client = OpenAI()
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Classifica l'email: sales, support, billing, other. "
                    "Rispondi SOLO con la categoria."
                )
            },
            {"role": "user", "content": email_text}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python classify_email.py <text>"}))
        sys.exit(1)

    email = sys.argv[1]
    category = classify(email)
    print(json.dumps({"category": category, "original": email[:100]}))

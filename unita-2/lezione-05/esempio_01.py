import os
from openai import OpenAI

client = OpenAI()

def classify_email_ai(subject, body):
    """Classificazione AI: capisce il contesto."""
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Classifica l'email in: billing, support, sales, other. "
                    "Rispondi SOLO con la categoria."
                )
            },
            {"role": "user", "content": f"Subject: {subject}\nBody: {body}"}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()

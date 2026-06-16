# api_server.py
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()
client = OpenAI()

class ClassifyRequest(BaseModel):
    text: str

@app.post("/classify")
def classify(req: ClassifyRequest):
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "Classifica: sales, support, billing, other."},
            {"role": "user", "content": req.text}
        ],
        temperature=0
    )
    return {"category": response.choices[0].message.content.strip().lower()}

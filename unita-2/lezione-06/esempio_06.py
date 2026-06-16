import os
import json
import base64
from openai import OpenAI

client = OpenAI()

def encode_image(image_path):
    """Converte un'immagine in base64 per l'invio all'API."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def extract_invoice_data(image_path):
    """Estrae dati strutturati da una fattura."""
    base64_image = encode_image(image_path)

    response = client.chat.completions.create(
        model=os.getenv("VISION_MODEL", "gpt-4o-mini"),
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Estrai dalla fattura in formato JSON: "
                        "numero_fattura, data, fornitore, "
                        "importo_totale, iva, voci (lista con "
                        "descrizione e importo). "
                        "Rispondi SOLO con JSON valido."
                    )
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{base64_image}"
                    }
                }
            ]
        }],
        temperature=0
    )

    raw = response.choices[0].message.content
    raw = raw.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(raw)

# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 6 U2: *Document Intelligence* con Python"""

# === Frammento 1 ===
EXTRACTION_PROMPT = """Estrai i seguenti campi dalla fattura in JSON.

Schema atteso:
{
  "numero_fattura": "string",
  "data": "YYYY-MM-DD",
  "fornitore": {"ragione_sociale": "string", "piva": "string"},
  "importo_totale": number,
  "iva": number,
  "voci": [{"descrizione": "string", "importo": number}]
}

Regole:
- Se un campo non è presente, usa null. Non inventare.
- Importi senza simbolo valuta, punto come separatore decimale.
- Rispondi SOLO con il JSON, senza testo o code fence.
"""

# === Frammento 2 ===
def validate_invoice(invoice: Fattura, tolerance=0.02):
    """Controlli di coerenza oltre allo schema."""
    somma_voci = sum(v.importo for v in invoice.voci)
    if abs(somma_voci + invoice.iva - invoice.importo_totale) > tolerance:
        return False, "Somma voci + IVA non coerente con totale"
    return True, "OK"

# === Frammento 3 ===
def classify_document(text):
    """Classifica un documento in categorie predefinite."""
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Classifica il documento: invoice, contract, "
                    "report, other. Rispondi SOLO con la categoria."
                )
            },
            {"role": "user", "content": text[:2000]}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()


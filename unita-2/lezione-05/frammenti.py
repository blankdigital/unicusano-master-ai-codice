# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 5 U2: Automazione tradizionale vs AI-*powered*"""

# === Frammento 1 ===
def classify_hybrid(subject: str, body: str) -> str:
    """Rule-based first, AI fallback per i casi ambigui."""
    # Strato 1: regole esplicite ad alta confidenza
    text = f"{subject} {body}".lower()
    if any(w in text for w in ["fattura", "invoice", "pagamento"]):
        return "billing"
    if "tracking" in text or "stato ordine" in text:
        return "order_status"

    # Strato 2: AI solo se le regole non hanno classificato
    return classify_email_ai(subject, body)

# === Frammento 2 ===
def classify_email_rules(subject, body):
    """Classificazione basata su keyword: veloce ma fragile."""
    text = f"{subject} {body}".lower()

    if any(w in text for w in ["fattura", "invoice", "pagamento"]):
        return "billing"
    elif any(w in text for w in ["problema", "errore", "bug"]):
        return "support"
    elif any(w in text for w in ["preventivo", "offerta", "demo"]):
        return "sales"
    else:
        return "other"


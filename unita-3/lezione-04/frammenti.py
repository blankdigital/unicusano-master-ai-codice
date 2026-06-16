# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 4 U3: Uso avanzato dei *tool* e *output* strutturato"""

# === Frammento 1 ===
{
    "type": "object",
    "properties": {
        "order_id": {
            "type": "string",
            "pattern": "^CC[0-9]{6}$",
            "description": "ID ordine ClickCusano: CC seguito da 6 cifre"
        },
        "refund_amount": {
            "type": "number",
            "minimum": 0,
            "maximum": 5000,
            "description": "Importo rimborso in euro"
        },
        "reason": {
            "type": "string",
            "enum": ["damaged", "wrong_item", "changed_mind", "defective"]
        }
    },
    "required": ["order_id", "reason"]
}

# === Frammento 2 ===
def query_orders(customer_email: str, last_n: int = 5) -> list:
    """Recupera ultimi N ordini di un cliente per email."""
    # Validazione
    if not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", customer_email):
        return {"error": "invalid_email"}
    if not 1 <= last_n <= 20:
        return {"error": "last_n_out_of_range"}

    # Esecuzione con query parametrizzata
    conn = get_readonly_conn(timeout=5)
    rows = conn.execute(
        "SELECT id, date, total, status FROM orders "
        "WHERE customer_email = ? ORDER BY date DESC LIMIT ?",
        (customer_email, last_n)
    ).fetchall()

    # Output normalizzato
    return [
        {"id": r[0], "date": r[1].isoformat(), "total": r[2], "status": r[3]}
        for r in rows
    ]


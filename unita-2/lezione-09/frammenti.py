# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 9 U2: *Script* di automazione completo"""

# === Frammento 1 ===
def process_folder_idempotent(inbox, processed):
    for pdf in inbox.glob("*.pdf"):
        target = processed / pdf.name
        if target.exists():
            logger.info(f"Skip {pdf.name}: già processato")
            continue
        try:
            process_one(pdf)
            pdf.rename(target)
        except Exception:
            logger.exception(f"Errore su {pdf.name}, resta in inbox")


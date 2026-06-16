# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 13 U2: *Monitoring* & *Logging*"""

# === Frammento 1 ===
handler = RotatingFileHandler(
    "automation.log",
    maxBytes=10 * 1024 * 1024,   # 10 MB per file
    backupCount=5                 # Massimo 5 file di backup
)
handler.setFormatter(JSONFormatter())


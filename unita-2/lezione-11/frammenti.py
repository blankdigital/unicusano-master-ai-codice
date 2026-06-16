# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 11 U2: *Gestione degli errori nelle automazioni*"""

# === Frammento 1 ===
@retry(max_attempts=3, base_delay=2)
def call_api(data):
    response = requests.post(API_URL, json=data, timeout=10)
    response.raise_for_status()
    return response.json()

# === Frammento 2 ===
def process_with_fallback(data):
    try:
        return primary_process(data)
    except Exception as e:
        logger.warning(f"Primary fallito: {e}, provo fallback...")
        try:
            return fallback_process(data)
        except Exception as e2:
            logger.critical(f"Anche fallback fallito: {e2}")
            send_alert(f"Automazione bloccata: {e2}")
            raise


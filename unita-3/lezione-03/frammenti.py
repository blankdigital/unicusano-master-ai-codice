# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 3 U3: Il primo agent da zero"""

# === Frammento 1 ===
try:
    result = func(**func_args)
except ValidationError as e:
    result = {"error": "invalid_arguments", "details": str(e)}
except (TimeoutError, ConnectionError) as e:
    result = {"error": "transient_failure", "retry_suggested": True}
except Exception as e:
    log.exception("tool_failed", tool=func_name)
    result = {"error": "internal", "message": str(e)}

# === Frammento 2 ===
def get_order_status(order_id: str) -> dict:
    """Recupera stato ordine ClickCusano dal gestionale.

    order_id: 8 caratteri, formato 'CC' + 6 cifre numeriche (es. CC123456).
    Restituisce: stato, data ordine, tracking, ETA consegna.
    Usare quando il cliente chiede 'dov'è il mio ordine' o simili.
    """
    ...

def get_shipping_info(order_id: str) -> dict:
    """Restituisce il dettaglio spedizione (corriere, tracking URL,
    tentativi di consegna, indirizzo registrato). Usare DOPO
    get_order_status quando serve dettaglio sulla logistica."""
    ...

def start_return(order_id: str, reason_code: str) -> dict:
    """Avvia procedura di reso. reason_code in {damaged, wrong_item,
    changed_mind, defective}. Genera label di reso e la invia via email.
    NON usare se l'ordine è < 14 giorni: in quel caso il cliente può
    semplicemente rifiutare la consegna."""
    ...

def escalate_to_human(reason: str, urgency: str) -> dict:
    """Crea ticket per il team CS umano. urgency in {low, normal, high}.
    Usare quando: il caso esce dal perimetro dei 4 casi noti,
    il cliente è arrabbiato, il valore ordine > 500 euro,
    o l'agent ha fallito 2 volte di seguito a risolvere."""
    ...


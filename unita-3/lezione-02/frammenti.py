# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 2 U3: LLM API come cervello dell'agent"""

# === Frammento 1 ===1 ===
response = client.chat.completions.create(...)
usage = response.usage  # prompt_tokens, completion_tokens, total_tokens
log.info(
    "llm_call",
    model=MODEL,
    prompt_tokens=usage.prompt_tokens,
    completion_tokens=usage.completion_tokens,
    cost_estimate=estimate_cost(MODEL, usage)
)

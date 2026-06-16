# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 12 U3: Testare gli agent"""

# === Frammento 1 ===
# fixtures/mock_llm.py
class ScriptedLLM:
    """Restituisce risposte scriptate in ordine.

    Utile per testare il loop dell'agent senza chiamate reali.
    """
    def __init__(self, scripted_responses: list):
        self.responses = list(scripted_responses)
        self.calls = []

    def complete(self, messages, tools=None):
        self.calls.append({"messages": messages, "tools": tools})
        if not self.responses:
            raise RuntimeError("Nessuna risposta scriptata rimanente")
        return self.responses.pop(0)

# === Frammento 2 ===
golden_examples = [
    {
        "id": "spedizione_standard",
        "query": "Quanto ci mette ad arrivare un ordine in Sicilia?",
        "must_contain": ["48", "ore", "Sicilia"],
        "must_not_contain": ["non lo so", "contatta"],
        "must_call_tool": "shipping_policy",
    },
    {
        "id": "reso_oltre_30gg",
        "query": "Posso restituire un prodotto comprato 45 giorni fa?",
        "must_contain": ["30 giorni", "scaduto"],
        "expected_outcome": "deny",
    },
]


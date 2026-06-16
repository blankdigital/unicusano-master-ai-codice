# agent_from_scratch.py
"""
Agent costruito DA ZERO: solo Python + OpenAI SDK.
Nessun framework. Questo è il pattern fondamentale.

L'agent può:
- Rispondere a domande generiche
- Chiamare tool (funzioni Python) quando serve
- Iterare: usare più tool in sequenza
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

# ── STEP 1: Definire i tool (funzioni Python normali) ──────────

def get_weather(city: str) -> dict:
    """Restituisce il meteo di una città (simulato)."""
    # In produzione: chiamerebbe un'API meteo reale
    weather_data = {
        "Milano": {"temp": 22, "condition": "soleggiato"},
        "Roma": {"temp": 26, "condition": "nuvoloso"},
        "Londra": {"temp": 15, "condition": "pioggia"},
    }
    return weather_data.get(city, {"temp": 20, "condition": "sconosciuto"})

def search_database(query: str) -> list:
    """Cerca nel database clienti (simulato)."""
    # In produzione: query a database reale
    fake_db = [
        {"name": "Acme Corp", "sector": "tech", "revenue": "10M"},
        {"name": "Beta Srl", "sector": "retail", "revenue": "2M"},
    ]
    return [c for c in fake_db if query.lower() in json.dumps(c).lower()]

# Registro dei tool disponibili: nome -> funzione
TOOL_REGISTRY = {
    "get_weather": get_weather,
    "search_database": search_database,
}

# ── STEP 2: Descrivere i tool per l'LLM (schema JSON) ──────────
# Questo schema dice all'LLM COSA può fare e CON QUALI parametri.
# Il formato è standard OpenAI, ma il concetto è lo stesso per tutti i provider.

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Ottieni il meteo attuale di una città",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Nome della città, es. Milano"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_database",
            "description": "Cerca clienti nel database per nome, settore o altri criteri",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Termine di ricerca"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

# ── STEP 3: L'agent loop ───────────────────────────────────────

def run_agent(user_input: str, max_iterations: int = 5):
    """Esegue l'agent loop completo.

    max_iterations: limite di sicurezza per evitare loop infiniti.
    """
    messages = [
        {
            "role": "system",
            "content": (
                "Sei un assistente che può usare tool per rispondere. "
                "Usa i tool quando servono informazioni che non hai. "
                "Rispondi in italiano."
            )
        },
        {"role": "user", "content": user_input}
    ]

    for iteration in range(max_iterations):
        # Chiedi all'LLM cosa fare
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto"  # L'LLM decide se usare tool o no
        )

        message = response.choices[0].message
        tool_calls = message.tool_calls

        # Se l'LLM NON vuole usare tool, ha la risposta finale
        if not tool_calls:
            return message.content

        # L'LLM vuole usare uno o più tool
        messages.append(message)  # Aggiungi la richiesta dell'LLM

        for tool_call in tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments)

            print(f"  [Agent] Chiamo tool: {func_name}({func_args})")

            # Esegui il tool
            func = TOOL_REGISTRY.get(func_name)
            if func:
                result = func(**func_args)
            else:
                result = {"error": f"Tool '{func_name}' non trovato"}

            print(f"  [Agent] Risultato: {result}")

            # Passa il risultato all'LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False)
            })

        # Torna all'inizio del loop: l'LLM vedrà i risultati
        # e deciderà se rispondere o chiamare altri tool

    return "Raggiunto il limite massimo di iterazioni."


# ── Test ────────────────────────────────────────────────────────
if __name__ == "__main__":
    queries = [
        "Che tempo fa a Milano?",
        "Cerca clienti nel settore tech",
        "Che tempo fa a Roma e cerca clienti retail",  # Multi-tool!
    ]

    for query in queries:
        print(f"\nUtente: {query}")
        print("-" * 50)
        result = run_agent(query)
        print(f"Agent: {result}")

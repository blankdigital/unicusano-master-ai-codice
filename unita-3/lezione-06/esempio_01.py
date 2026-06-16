# react_agent.py
"""
Agent con pattern ReAct implementato da zero.
Il reasoning è esplicito nei messaggi.
"""

import os
import json
import re
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

# Tool disponibili
def search_web(query: str) -> str:
    """Simula una ricerca web."""
    return f"Risultati per '{query}': articolo1 su AI agents, articolo2 su automazione..."

def calculate(expression: str) -> str:
    """Calcolo matematico in ambiente confinato (builtins rimossi, nomi vietati)."""
    # Parser sicuro per espressioni matematiche
    allowed_chars = set("0123456789+-*/.() ")
    if not all(c in allowed_chars for c in expression):
        return "Errore: espressione non valida"
    try:
        # ast.literal_eval non supporta operazioni, usiamo compile
        code = compile(expression, "<string>", "eval")
        # Verifica che non ci siano chiamate a funzione
        for name in code.co_names:
            return f"Errore: '{name}' non permesso"
        result = eval(code, {"__builtins__": {}})
        return str(result)
    except Exception as e:
        return f"Errore: {e}"

TOOLS = {"search_web": search_web, "calculate": calculate}

REACT_SYSTEM_PROMPT = """Sei un agent che ragiona passo dopo passo prima di agire.

Tool disponibili:
- search_web(query): cerca informazioni sul web
- calculate(expression): calcola espressioni matematiche

Per ogni richiesta, segui ESATTAMENTE questo formato:

Thought: [il tuo ragionamento]
Action: [nome_tool]
Action Input: [input per il tool]

Dopo aver ricevuto il risultato, puoi fare altre azioni o dare la risposta finale:

Thought: [ragionamento sul risultato]
Final Answer: [risposta all'utente]

Inizia sempre con Thought. Rispondi in italiano."""

def run_react_agent(user_input: str, max_steps: int = 5):
    """Esegue agent con pattern ReAct."""
    messages = [
        {"role": "system", "content": REACT_SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    for step in range(max_steps):
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0
        )

        text = response.choices[0].message.content
        print(f"\n--- Step {step + 1} ---\n{text}")

        # Cerca "Final Answer" nel testo
        if "Final Answer:" in text:
            final = text.split("Final Answer:")[-1].strip()
            return final

        # Cerca "Action" e "Action Input"
        action_match = re.search(r"Action:\s*(\w+)", text)
        input_match = re.search(r"Action Input:\s*(.+)", text)

        if action_match and input_match:
            action = action_match.group(1)
            action_input = input_match.group(1).strip()

            # Esegui il tool
            tool_func = TOOLS.get(action)
            if tool_func:
                result = tool_func(action_input)
            else:
                result = f"Tool '{action}' non disponibile"

            print(f"  Observation: {result}")

            # Aggiungi al contesto
            messages.append({"role": "assistant", "content": text})
            messages.append({"role": "user", "content": f"Observation: {result}"})
        else:
            # L'LLM non ha seguito il formato, restituisci il testo
            return text

    return "Raggiunto limite massimo di step."

if __name__ == "__main__":
    result = run_react_agent("Quanto fa il 15% di 2500? E poi cerca info su AI agents.")
    print(f"\nRisposta finale: {result}")

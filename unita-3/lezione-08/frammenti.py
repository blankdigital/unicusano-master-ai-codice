# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 8 U3: Panoramica dei framework e quando usarli"""

# === Frammento 1 ===
# agent_with_framework.py
"""
Lo stesso agent della Lezione 3, ma usando un framework.
Nota come il pattern sottostante è identico.

ATTENZIONE: le API dei framework cambiano spesso.
Se questo codice non funziona, consultare la doc ufficiale.
"""

# Esempio concettuale con LangChain (verificare API aggiornate)
# from langchain_openai import ChatOpenAI
# from langchain.agents import create_tool_calling_agent
# from langchain_core.tools import tool
#
# @tool
# def get_weather(city: str) -> str:
#     """Ottieni il meteo di una città."""
#     return f"A {city} ci sono 22 gradi e sole."
#
# llm = ChatOpenAI(model="gpt-4o-mini")
# agent = create_tool_calling_agent(llm, tools=[get_weather], ...)
# result = agent.invoke({"input": "Che tempo fa a Milano?"})

# Il pattern è lo stesso dell'agent_from_scratch.py:
# 1. Definisci tool
# 2. Crea agent con LLM + tool
# 3. Agent loop (gestito dal framework)
# 4. Risultato

print("Vedi documentazione ufficiale del framework scelto per API aggiornate.")
print("Il PATTERN è sempre: LLM + Tools + Loop. I framework cambiano, il pattern no.")


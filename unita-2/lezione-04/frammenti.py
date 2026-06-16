# NOTA: questi sono FRAMMENTI DIDATTICI estratti dalla dispensa.
# Servono come riferimento alla lettura, NON ESEGUIRE direttamente questo file:
# alcuni frammenti dipendono da contesto definito nella dispensa (variabili,
# client, funzioni) e fallirebbero in isolamento. Per il codice eseguibile
# completo vedi gli esempio_NN.py della stessa lezione.

"""Frammenti didattici dalla dispensa - Lezione 4 U2: *Python in pratica per l'automazione*"""

# === Frammento 1 ===
# Variabili e tipi
api_key = "sk-..."       # stringa
temperature = 0.7         # float
is_production = False     # booleano

# Liste: collezioni ordinate
tools = ["n8n", "Zapier", "Make"]
for tool in tools:
    print(f"- {tool}")

# Dizionari: coppie chiave-valore (come JSON)
config = {
    "model": "gpt-4o-mini",
    "temperature": 0.7
}
print(config["model"])  # → gpt-4o-mini

# === Frammento 2 ===
# if / elif / else: decisioni
priority = "alta"
if priority == "alta":
    sla_ore = 4
elif priority == "media":
    sla_ore = 24
else:
    sla_ore = 72

# for: iterare su una collezione
emails = ["a@x.it", "b@y.it", "c@z.it"]
for email in emails:
    if "@x.it" in email:
        print(f"{email} è interno")

# while: ripetere finché una condizione è vera (utile per polling, retry)
tentativi = 0
max_tentativi = 3
while tentativi < max_tentativi:
    if prova_connessione():
        break
    tentativi += 1

# === Frammento 3 ===
def process_document(filename):
    """Processa un documento e restituisce il risultato."""
    result = f"Processed: {filename}"
    return result

output = process_document("invoice.pdf")

# === Frammento 4 ===
# Parametri con valore di default
def call_llm(prompt: str, model: str = "gpt-4o-mini", temperature: float = 0.0) -> str:
    """Wrapper per chiamate LLM con default ragionevoli."""
    ...

# *args e **kwargs: numero variabile di argomenti
def log_event(level: str, *messages, **metadata):
    """log_event('INFO', 'msg1', 'msg2', user='laura', op='classify')."""
    full_msg = " ".join(messages)
    print(f"[{level}] {full_msg} | {metadata}")

# Annotazioni di tipo (type hints): non obbligatorie ma molto utili
def somma_importi(fatture: list[dict]) -> float:
    return sum(f["totale"] for f in fatture)

# === Frammento 5 ===
# Da una lista di fatture, estrai gli importi sopra soglia
totali = [f["totale"] for f in fatture if f["totale"] > 1000]

# Da una lista di clienti, costruisci un dizionario id → email
indice = {c["id"]: c["email"] for c in clienti}

# Pulizia di una lista di stringhe: strip e lowercase, scartando i vuoti
puliti = [s.strip().lower() for s in input_raw if s.strip()]

# === Frammento 6 ===
import json

# Scrivere JSON
data = {"nome": "ClickCusano", "dipendenti": 50}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Leggere JSON
with open("data.json", "r") as f:
    loaded = json.load(f)

# === Frammento 7 ===
import csv

# CSV in lettura come lista di dizionari (header come chiavi)
with open("clienti.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    clienti = [riga for riga in reader]

# CSV in scrittura
campi = ["id", "email", "segmento"]
with open("output.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=campi)
    writer.writeheader()
    writer.writerows(clienti)

# === Frammento 8 ===
import requests

response = requests.get("https://api.github.com")
print(response.status_code)  # → 200
data = response.json()       # Converte la risposta JSON in dizionario

# === Frammento 9 ===
try:
    result = process_document("missing.pdf")
except FileNotFoundError:
    print("File non trovato")
except Exception as e:
    print(f"Errore generico: {e}")

# === Frammento 10 ===
import os

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "gpt-4o-mini")  # Con valore di default


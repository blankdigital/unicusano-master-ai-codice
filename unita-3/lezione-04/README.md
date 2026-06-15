# Unità 3 — Lezione 04: Tool Use avanzato e structured output

Codice di accompagnamento alla lezione. Per la teoria, fare riferimento al capitolo corrispondente della dispensa Unità 3.

## Contenuto

Gli esempi di codice di questa lezione vengono pubblicati progressivamente durante l'erogazione del corso. Aggiornare il *repository* con `git pull` prima di ogni sessione per ottenere l'ultima versione.

## Come eseguire

1. Assicurarsi di avere completato l'ambiente di sviluppo descritto nell'Unità 2 (Python, *virtual environment*, eventualmente Docker).
2. Entrare nella cartella della lezione:
   ```bash
   cd unita-3/lezione-04
   ```
3. Configurare le variabili d'ambiente nel file `.env` (chiavi API LLM, eventuali endpoint locali). Esempio in `.env.example` se presente.
4. Installare eventuali dipendenze aggiuntive:
   ```bash
   pip install -r requirements.txt
   ```
5. Eseguire gli script seguendo le indicazioni della dispensa.

## Variabili d'ambiente tipiche per l'Unità 3

```
# Esempio: variabili LLM (compilare con valori reali)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
MODEL_NAME=gpt-4o-mini

# Opzionale: Ollama locale
# OLLAMA_BASE_URL=http://localhost:11434
```

## Sicurezza

Non committare MAI il file `.env` con valori reali. È protetto dal `.gitignore` globale del progetto.

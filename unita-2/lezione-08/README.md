# Lezione 8: Integrare Python con n8n

Materiale di codice per la Lezione 8 dell'Unità 2 del Master in AI Marketing & Business Automation, UniCusano.

## Setup

Installa le dipendenze Python:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# .\venv\Scripts\Activate.ps1  # Windows PowerShell
pip install -r requirements.txt
```

Pacchetti richiesti:
- `fastapi`
- `openai`
- `pydantic`

Copia `.env.example` come `.env` e compila le variabili:

```bash
cp .env.example .env
# Modifica .env con i tuoi valori
```

## File

### Codice Python

- `esempio_01.py` — script standalone eseguibile
- `esempio_02.py` — script standalone eseguibile

## Esecuzione

```bash
python esempio_01.py
python esempio_02.py
```

## Riferimento

Codice di accompagnamento alla Lezione 8 della dispensa Unità 2. Per il contesto teorico e gli esempi guidati, consulta la dispensa nel materiale del corso.


## Note di esecuzione

- `esempio_01.py` è uno script di automazione standard, eseguibile con `python esempio_01.py`.
- `esempio_02.py` (classify_email.py) è progettato per essere chiamato da n8n via CLI, accetta il testo dell'email come argomento:

```bash
python esempio_02.py "Ciao, vorrei restituire il prodotto..."
# Output: {"category": "support", "original": "..."}
```

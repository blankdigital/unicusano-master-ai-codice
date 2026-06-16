# Lezione 10: Agent come API con FastAPI

Materiale di codice per la Lezione 10 dell'Unità 3 del Master in AI Marketing & Business Automation, UniCusano.

## Setup

Installa le dipendenze Python:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# .\venv\Scripts\Activate.ps1  # Windows PowerShell
pip install -r requirements.txt
```

Pacchetti richiesti:
- `agent_from_scratch`
- `fastapi`
- `pydantic`
- `python-dotenv`

Copia `.env.example` come `.env` e compila le variabili:

```bash
cp .env.example .env
# Modifica .env con i tuoi valori
```

## File

### Codice Python

- `agent_from_scratch.py` — dipendenza locale (copia da `unita-3/lezione-03/`)
- `esempio_01.py` — script standalone eseguibile

### Script shell

- `script_01.sh`

## Esecuzione

```bash
python esempio_01.py
```

## Riferimento

Codice di accompagnamento alla Lezione 10 della dispensa Unità 3. Per il contesto teorico e gli esempi guidati, consulta la dispensa nel materiale del corso.

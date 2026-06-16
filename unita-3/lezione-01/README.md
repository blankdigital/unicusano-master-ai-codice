# Lezione 1: (senza titolo)

Materiale di codice per la Lezione 1 dell'Unità 3 del Master in AI Marketing & Business Automation, UniCusano.

## Setup

Installa le dipendenze Python:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# .\venv\Scripts\Activate.ps1  # Windows PowerShell
pip install -r requirements.txt
```

Pacchetti richiesti:
- `openai`
- `python-dotenv`

Copia `.env.example` come `.env` e compila le variabili:

```bash
cp .env.example .env
# Modifica .env con i tuoi valori
```

## File

### Codice Python

- `test_setup.py` — verifica setup ambiente (esegui prima di tutto)

### Script shell

- `script_01.sh`
- `script_02.sh`

## Esecuzione

```bash
python test_setup.py
```

## Riferimento

Codice di accompagnamento alla Lezione 1 della dispensa Unità 3. Per il contesto teorico e gli esempi guidati, consulta la dispensa nel materiale del corso.

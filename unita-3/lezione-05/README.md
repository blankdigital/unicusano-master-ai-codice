# Lezione 5: Memoria e contesto

Materiale di codice per la Lezione 5 dell'Unità 3 del Master in AI Marketing & Business Automation, UniCusano.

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

- `esempio_01.py` — script standalone eseguibile

## Esecuzione

```bash
python esempio_01.py
```

## Riferimento

Codice di accompagnamento alla Lezione 5 della dispensa Unità 3. Per il contesto teorico e gli esempi guidati, consulta la dispensa nel materiale del corso.


## Note di esecuzione

- `esempio_01.py` apre una chat interattiva: dopo `python esempio_01.py` il prompt rimane in attesa di input dell'utente. Per uscire, digita `quit` o premi `Ctrl+C`.

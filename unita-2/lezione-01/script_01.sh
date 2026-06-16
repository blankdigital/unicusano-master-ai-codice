# Creare un virtual environment nella cartella del progetto
python -m venv venv

# Attivare (Windows)
venv\Scripts\activate

# Attivare (macOS/Linux)
source venv/bin/activate

# Installare una libreria
pip install requests

# Salvare le dipendenze
pip freeze > requirements.txt

# Reinstallare le dipendenze su un altro computer
pip install -r requirements.txt

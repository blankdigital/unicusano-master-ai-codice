# Inizio: allineo il branch locale al remoto
git pull

# Lavoro su un file, controllo cosa è cambiato
git status
git diff src/classify_email.py

# Aggiungo solo il file che ho terminato
git add src/classify_email.py

# Verifico che nello stage ci sia solo quello
git status

# Salvo lo snapshot con un messaggio descrittivo (imperativo, in italiano o inglese, coerente nel progetto)
git commit -m "Aggiungi classificazione email rule-based"

# Continuo a lavorare, ne faccio un altro
git add src/utils.py
git commit -m "Refactor utility di parsing testo"

# A fine sessione condivido tutto
git push

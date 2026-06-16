# Costruire l'immagine
docker build -t pdf-automation .

# Eseguire con variabili d'ambiente e volume per i dati
docker run \
  --env-file .env \
  -v ./documents:/app/documents \
  pdf-automation

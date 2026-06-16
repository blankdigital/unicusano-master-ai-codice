# 1. Clone del repository
git clone <REPO_URL>
cd automation-prod

# 2. Configurazione environment
cp .env.template .env
# Compilare .env con i propri valori

# 3. Build e avvio
docker compose build
docker compose up -d

# 4. Verifica
docker compose ps          # Tutti i servizi "running"?
docker compose logs -f     # Errori nel log?

# 5. Test
# Inserire un PDF in ./documents e verificare che venga processato

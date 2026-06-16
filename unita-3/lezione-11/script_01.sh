# Build e start
docker compose build
docker compose up -d

# Verifica
docker compose ps
docker compose logs -f agent-api

# Test
curl http://localhost:8000/health

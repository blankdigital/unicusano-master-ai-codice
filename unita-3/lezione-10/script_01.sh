# Start
uvicorn api:app --reload

# Test con curl
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question": "Che tempo fa a Milano?"}'

# Oppure: apri http://localhost:8000/docs nel browser

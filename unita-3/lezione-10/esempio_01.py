# api.py
"""
FastAPI wrapper per esporre l'agent come API REST.
"""

import os
import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

# Import del nostro agent (dalla Lezione 3)
from agent_from_scratch import run_agent

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Agent API", version="1.0")

# ── Modelli request/response (versione minimale didattica) ──────
# La versione di produzione ClickCusano aggiunge customer_id e
# conversation_id (vedi prosa sopra). Qui restano fuori per
# focalizzare l'attenzione sull'endpoint base e l'integrazione
# dell'agent loop con FastAPI.

class QueryRequest(BaseModel):
    question: str
    max_iterations: int = 5

class QueryResponse(BaseModel):
    answer: str

class HealthResponse(BaseModel):
    status: str
    model: str

# ── Endpoint ────────────────────────────────────────────────────

@app.get("/health", response_model=HealthResponse)
def health():
    """Health check."""
    return HealthResponse(
        status="ok",
        model=os.getenv("MODEL_NAME", "gpt-4o-mini")
    )

@app.post("/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):
    """Invia una domanda all'agent."""
    try:
        logger.info(f"Query: {request.question}")
        answer = run_agent(request.question, max_iterations=request.max_iterations)
        logger.info(f"Risposta: {len(answer)} chars")
        return QueryResponse(answer=answer)
    except Exception as e:
        logger.error(f"Errore: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Run: uvicorn api:app --reload
# Docs: http://localhost:8000/docs (Swagger automatico!)

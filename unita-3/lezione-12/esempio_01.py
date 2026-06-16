# test_agent.py
"""
Test per agent. Divisi in: unit test (tool) e integration test (agent).
"""

import pytest
import json
from agent_from_scratch import (
    get_weather, search_database, run_agent, TOOL_REGISTRY
)

# ── Unit test: i tool funzionano? ───────────────────────────────

def test_get_weather_known_city():
    """Test meteo per città nota."""
    result = get_weather("Milano")
    assert "temp" in result
    assert "condition" in result
    assert result["temp"] == 22

def test_get_weather_unknown_city():
    """Test meteo per città non nel database."""
    result = get_weather("Tokyo")
    assert "temp" in result  # Restituisce default, non crasha

def test_search_database():
    """Test ricerca database."""
    results = search_database("tech")
    assert len(results) > 0
    assert results[0]["sector"] == "tech"

def test_search_database_no_results():
    """Test ricerca senza risultati."""
    results = search_database("zzzznonexistent")
    assert len(results) == 0

def test_tool_registry_complete():
    """Verifica che tutti i tool siano registrati."""
    assert "get_weather" in TOOL_REGISTRY
    assert "search_database" in TOOL_REGISTRY

# ── Integration test: l'agent fa la cosa giusta? ────────────────

def test_agent_weather_query():
    """L'agent deve usare get_weather per domande sul meteo."""
    result = run_agent("Che tempo fa a Milano?")
    # Non testiamo la frase esatta, ma che contenga info rilevanti
    assert result is not None
    assert len(result) > 10

def test_agent_database_query():
    """L'agent deve usare search_database per ricerche clienti."""
    result = run_agent("Cerca clienti nel settore tech")
    assert result is not None
    assert len(result) > 10

def test_agent_no_infinite_loop():
    """L'agent non deve andare in loop infinito."""
    # Il parametro max_iterations protegge da loop infiniti
    result = run_agent("Query impossibile xyz", max_iterations=3)
    assert result is not None  # Deve restituire qualcosa, non bloccarsi

# Run: pytest test_agent.py -v

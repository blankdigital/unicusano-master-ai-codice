# advanced_tools.py
"""
Tool avanzati e structured output.
"""

import os
import json
import sqlite3
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

# ── Tool: Database query (con protezione SQL injection) ─────────

def query_customers(sector: str = None, min_revenue: int = None) -> list:
    """Query database clienti con filtri sicuri.

    NOTA: MAI passare SQL raw dall'LLM al database.
    Usare sempre query parametrizzate.
    """
    conn = sqlite3.connect("customers.db")
    cursor = conn.cursor()

    query = "SELECT name, sector, revenue FROM customers WHERE 1=1"
    params = []

    if sector:
        query += " AND sector = ?"
        params.append(sector)
    if min_revenue:
        query += " AND revenue >= ?"
        params.append(min_revenue)

    cursor.execute(query, params)
    results = [
        {"name": row[0], "sector": row[1], "revenue": row[2]}
        for row in cursor.fetchall()
    ]
    conn.close()
    return results

# ── Structured Output: forzare formato JSON preciso ─────────────

def analyze_customer(customer_data: dict) -> dict:
    """Analizza un cliente e restituisce output strutturato."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Analizza il cliente e rispondi SOLO con JSON valido "
                    "nel formato: "
                    '{"risk_level": "low|medium|high", '
                    '"opportunity_score": 1-10, '
                    '"recommended_action": "string", '
                    '"reasoning": "string"}'
                )
            },
            {
                "role": "user",
                "content": json.dumps(customer_data, ensure_ascii=False)
            }
        ],
        temperature=0,
        # Alcuni provider supportano response_format per forzare JSON
        response_format={"type": "json_object"}
    )

    raw = response.choices[0].message.content
    return json.loads(raw)

# Test
if __name__ == "__main__":
    analysis = analyze_customer({
        "name": "TechStartup Srl",
        "sector": "SaaS",
        "revenue": "500K",
        "employees": 12,
        "growth_rate": "40% YoY"
    })
    print(json.dumps(analysis, indent=2, ensure_ascii=False))

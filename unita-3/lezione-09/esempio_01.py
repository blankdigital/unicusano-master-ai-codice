# multi_agent.py
"""
Sistema multi-agent: pattern Sequential e Parallel.
Implementazione pura Python, nessun framework.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor

load_dotenv()
client = OpenAI()
MODEL = os.getenv("MODEL_NAME", "gpt-4o-mini")

def run_agent_step(role: str, goal: str, input_text: str) -> str:
    """Esegue un singolo agent step."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": f"Sei un {role}. Il tuo obiettivo: {goal}. Rispondi in italiano."
            },
            {"role": "user", "content": input_text}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content

# ── Pattern 1: Sequential Pipeline ─────────────────────────────

def content_pipeline(topic: str) -> dict:
    """Pipeline: Researcher > Writer > Editor."""
    print(f"[Pipeline] Topic: {topic}\n")

    # Step 1: Ricerca
    print("[1/3] Researcher al lavoro...")
    research = run_agent_step(
        role="Content Researcher",
        goal="Trova 3-5 punti chiave sull'argomento",
        input_text=f"Ricerca approfondita su: {topic}"
    )
    print(f"  Research: {research[:100]}...\n")

    # Step 2: Scrittura (usa output del researcher)
    print("[2/3] Writer al lavoro...")
    article = run_agent_step(
        role="Content Writer",
        goal="Scrivi un articolo di 200 parole basato sulla ricerca",
        input_text=f"Basandoti su questa ricerca, scrivi un articolo:\n\n{research}"
    )
    print(f"  Article: {article[:100]}...\n")

    # Step 3: Editing (usa output del writer)
    print("[3/3] Editor al lavoro...")
    final = run_agent_step(
        role="Content Editor",
        goal="Migliora l'articolo: correggi, rendi più chiaro, verifica fatti",
        input_text=f"Revisiona questo articolo:\n\n{article}"
    )
    print(f"  Final: {final[:100]}...\n")

    return {"research": research, "draft": article, "final": final}

# ── Pattern 2: Parallel (Fan-out / Fan-in) ─────────────────────

def parallel_analysis(company: str) -> dict:
    """3 analisti in parallelo, poi un sintetizzatore."""
    print(f"[Parallel] Analisi di: {company}\n")

    # Fan-out: 3 analisi in parallelo
    tasks = [
        ("Competitor Analyst", "Analizza i competitor principali", f"Analisi competitor di {company}"),
        ("Market Analyst", "Analizza i trend di mercato", f"Analisi mercato per {company}"),
        ("Customer Analyst", "Analizza i bisogni dei clienti", f"Analisi clienti di {company}"),
    ]

    results = {}
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = {
            executor.submit(run_agent_step, role, goal, prompt): role
            for role, goal, prompt in tasks
        }
        for future in futures:
            role = futures[future]
            results[role] = future.result()
            print(f"  [{role}] Completato")

    # Fan-in: sintetizza i risultati
    print("\n[Synthesizer] Combinando i risultati...")
    combined = "\n\n".join(f"## {role}\n{text}" for role, text in results.items())

    synthesis = run_agent_step(
        role="Strategy Synthesizer",
        goal="Combina le 3 analisi in una strategia di 200 parole",
        input_text=f"Sintetizza queste analisi in una strategia:\n\n{combined}"
    )

    results["synthesis"] = synthesis
    return results

# ── Test ────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("SEQUENTIAL PIPELINE")
    print("=" * 60)
    result = content_pipeline("AI agents nel business")

    print("\n" + "=" * 60)
    print("PARALLEL ANALYSIS")
    print("=" * 60)
    result = parallel_analysis("startup SaaS B2B")
    print(f"\nStrategia finale:\n{result['synthesis']}")

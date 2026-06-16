# cost_tracker.py
"""
Tracking costi LLM. I prezzi vanno aggiornati periodicamente
consultando le pricing page dei provider.
"""

import json
import logging
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

class CostTracker:
    """Traccia costi delle chiamate LLM.

    NOTA: i prezzi cambiano spesso. Aggiornare PRICING
    consultando le pricing page ufficiali dei provider.
    """

    # Prezzi per 1M token (AGGIORNARE PERIODICAMENTE!)
    # Fonte: pricing page ufficiali dei provider
    PRICING = {
        # OpenAI (consultare: platform.openai.com/pricing)
        "gpt-4o": {"input": 2.50, "output": 10.0},
        "gpt-4o-mini": {"input": 0.15, "output": 0.60},
        # Anthropic (consultare: anthropic.com/pricing)
        "claude-sonnet-4-20250514": {"input": 3.0, "output": 15.0},
        # Aggiungi altri modelli secondo necessità
    }

    def __init__(self, log_file="cost_log.jsonl"):
        self.log_file = Path(log_file)
        self.session_costs = []

    def track_call(self, model: str, input_tokens: int, output_tokens: int, task: str = ""):
        """Registra una chiamata."""
        pricing = self.PRICING.get(model, {"input": 0, "output": 0})

        input_cost = (input_tokens / 1_000_000) * pricing["input"]
        output_cost = (output_tokens / 1_000_000) * pricing["output"]
        total_cost = input_cost + output_cost

        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost_usd": round(total_cost, 6),
            "task": task
        }

        self.session_costs.append(entry)

        # Append al file log (JSONL: una riga JSON per entry)
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")

        return entry

    def session_summary(self) -> dict:
        """Riepilogo costi della sessione corrente."""
        total_cost = sum(e["cost_usd"] for e in self.session_costs)
        total_input = sum(e["input_tokens"] for e in self.session_costs)
        total_output = sum(e["output_tokens"] for e in self.session_costs)

        return {
            "calls": len(self.session_costs),
            "total_input_tokens": total_input,
            "total_output_tokens": total_output,
            "total_cost_usd": round(total_cost, 4),
        }

# Uso
if __name__ == "__main__":
    tracker = CostTracker()

    # Simula alcune chiamate
    tracker.track_call("gpt-4o-mini", input_tokens=500, output_tokens=200, task="classify")
    tracker.track_call("gpt-4o-mini", input_tokens=1000, output_tokens=500, task="generate")
    tracker.track_call("gpt-4o", input_tokens=2000, output_tokens=1000, task="analyze")

    summary = tracker.session_summary()
    print(json.dumps(summary, indent=2))

import json
from pathlib import Path

class SimpleMetrics:
    """Tracker di metriche basato su file JSON."""

    def __init__(self, metrics_file="metrics.json"):
        self.file = Path(metrics_file)
        self.data = self._load()

    def _load(self):
        if self.file.exists():
            return json.loads(self.file.read_text())
        return {"processed": 0, "errors": 0, "total_time_seconds": 0}

    def _save(self):
        self.file.write_text(json.dumps(self.data, indent=2))

    def record_success(self, duration_seconds):
        self.data["processed"] += 1
        self.data["total_time_seconds"] += duration_seconds
        self._save()

    def record_error(self):
        self.data["errors"] += 1
        self._save()

    def summary(self):
        total = self.data["processed"] + self.data["errors"]
        error_rate = self.data["errors"] / total if total > 0 else 0
        avg_time = (
            self.data["total_time_seconds"] / self.data["processed"]
            if self.data["processed"] > 0 else 0
        )
        return {
            "total_runs": total,
            "success_rate": f"{(1 - error_rate) * 100:.1f}%",
            "avg_processing_time": f"{avg_time:.2f}s",
        }

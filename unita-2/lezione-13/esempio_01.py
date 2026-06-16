import logging
import json
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler

class JSONFormatter(logging.Formatter):
    """Formatter che produce log in JSON."""
    def format(self, record):
        log_obj = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
        }
        if record.exc_info and record.exc_info[0]:
            log_obj["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_obj)

import time
import logging
from functools import wraps

logger = logging.getLogger(__name__)

def retry(max_attempts=3, base_delay=1, max_delay=30):
    """Decorator per retry con exponential backoff."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(
                            f"{func.__name__} fallito dopo "
                            f"{max_attempts} tentativi: {e}"
                        )
                        raise
                    delay = min(
                        base_delay * (2 ** (attempt - 1)), max_delay
                    )
                    logger.warning(
                        f"{func.__name__} tentativo {attempt} fallito, "
                        f"retry tra {delay}s: {e}"
                    )
                    time.sleep(delay)
        return wrapper
    return decorator

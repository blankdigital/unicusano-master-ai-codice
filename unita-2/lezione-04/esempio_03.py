import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

def classify(text: str) -> str:
    logger.debug("Input ricevuto: %s", text[:80])
    try:
        result = call_llm(text)
        logger.info("Classificazione: %s", result)
        return result
    except Exception:
        logger.exception("Errore in classify()")  # include traceback
        raise

import logging
import uuid

run_id = str(uuid.uuid4())[:8]
logger = logging.getLogger("pipeline")

def process_one(pdf):
    doc_id = str(uuid.uuid4())[:8]
    logger.info(f"[run={run_id} doc={doc_id}] start {pdf.name}")
    try:
        # ... processing ...
        logger.info(f"[run={run_id} doc={doc_id}] success")
    except Exception:
        logger.exception(f"[run={run_id} doc={doc_id}] failed")

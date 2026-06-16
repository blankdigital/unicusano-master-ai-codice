import re

PIVA_RE = re.compile(r"\b\d{11}\b")
TOTALE_RE = re.compile(r"totale[\s:]+€?\s*([\d.,]+)", re.IGNORECASE)

def extract_with_regex(text):
    piva = PIVA_RE.search(text)
    totale = TOTALE_RE.search(text)
    return {
        "piva": piva.group(0) if piva else None,
        "totale": totale.group(1) if totale else None,
    }

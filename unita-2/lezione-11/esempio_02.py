from pydantic import BaseModel, Field, EmailStr, ValidationError

# NOTA: questo è un FRAMMENTO didattico estratto dalla dispensa.
# Il blocco try/except va inserito DENTRO una funzione che processa raw_data.
# Esempio di uso:

class LeadInput(BaseModel):
    email: EmailStr
    company: str = Field(min_length=1, max_length=200)
    employees: int = Field(ge=0, le=1_000_000)


def process_lead(raw_data, logger, save_to_review_queue):
    """Valida un lead in input. Se non valido, lo scarta e lo manda in coda di review."""
    try:
        lead = LeadInput(**raw_data)
    except ValidationError as e:
        logger.warning(f"Input non valido, scartato: {e.errors()}")
        save_to_review_queue(raw_data, reason=str(e))
        return None
    return lead

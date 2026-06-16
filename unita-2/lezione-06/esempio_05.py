from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import date

class Voce(BaseModel):
    descrizione: str
    importo: float

class Fornitore(BaseModel):
    ragione_sociale: str
    piva: Optional[str] = None

class Fattura(BaseModel):
    numero_fattura: str
    data: date
    fornitore: Fornitore
    importo_totale: float
    iva: float
    voci: list[Voce]

    @field_validator("importo_totale", "iva")
    @classmethod
    def positivo(cls, v):
        if v < 0:
            raise ValueError("Importo deve essere positivo")
        return v

from pydantic import BaseModel, Field
from typing import Literal

class CustomerAnalysis(BaseModel):
    risk_level: Literal["low", "medium", "high"]
    opportunity_score: int = Field(ge=1, le=10)
    recommended_action: str
    reasoning: str

# Parsing con validazione automatica
raw = response.choices[0].message.content
analysis = CustomerAnalysis.model_validate_json(raw)
# Se l'output non rispetta lo schema, solleva ValidationError

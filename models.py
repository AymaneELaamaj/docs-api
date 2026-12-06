from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class Document(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nom: str = Field(min_length=1)
    type: str
    statut: Literal["brouillon", "en_revision", "valide"]
from pydantic import BaseModel, ConfigDict, Field
from .enums import KindSource

class KindIdentifierInput(BaseModel):
    """A kind's entry in a public database"""
    source: KindSource
    accession: str = Field(description='The entry: a PubChem CID, a UniProt accession, an FPbase slug, an RRID number')
    model_config = ConfigDict(frozen=True, extra='forbid')
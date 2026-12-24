from pydantic import ConfigDict, Field
from .base import _DeferredModel
from .enums import KindSource

class KindIdentifierInput(_DeferredModel):
    """A kind's entry in a public database"""
    source: KindSource
    accession: str = Field(description='The entry: a PubChem CID, a UniProt accession, an FPbase slug, an RRID number')
    model_config = ConfigDict(frozen=True, extra='forbid')
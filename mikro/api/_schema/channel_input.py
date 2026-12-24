from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import ChannelEvidence

class ChannelInput(_DeferredModel):
    """What a channel shows or detects: kinds (their ids), on one channel"""
    shows: ID | None = Field(default=None, description='A kind it shows: MAP2, the nuclei')
    fluorophore: ID | None = Field(default=None, description='A fluorophore or stain it detects: AF488, hematoxylin')
    evidence: tuple[ChannelEvidence, ...] | None = Field(default=None, description='Only facts from these: DERIVED from the records, ASSERTED, NAME, SPECTRUM')

    @_signature_only
    def __init__(self, *, shows: 'IDCoercible | None'=None, fluorophore: 'IDCoercible | None'=None, evidence: 'Iterable[ChannelEvidence] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
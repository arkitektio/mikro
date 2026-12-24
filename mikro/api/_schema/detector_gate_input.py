from kanne.scalars import Duration, DurationCoercible
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only

class DetectorGateInput(_DeferredModel):
    """When a detector counted, within each laser period"""
    delay: Duration | None = Field(default=None, description='When it opens')
    width: Duration | None = Field(default=None, description='How long it stays open')

    @_signature_only
    def __init__(self, *, delay: 'DurationCoercible | None'=None, width: 'DurationCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class EncodedInput(_DeferredModel):
    """What a stretch of DNA or RNA is to encode, at least one of: both are of the same one"""
    product: ID | None = Field(default=None, description="The kind made from it, or carried by what is made from it: GFP finds a fusion protein's too")
    promoter: ID | None = Field(default=None, description='The promoter in front of it')

    @_signature_only
    def __init__(self, *, product: 'IDCoercible | None'=None, promoter: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
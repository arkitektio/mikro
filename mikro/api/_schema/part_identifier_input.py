from pydantic import ConfigDict, Field
from .base import _DeferredModel
from .enums import PartScope

class PartIdentifierInput(_DeferredModel):
    """Names a part. An app is held to `value` being unique within `scope`; the server adds which app from the login"""
    scope: PartScope = Field(description='How much `value` names')
    value: str = Field(description='The serial number, article number or design name')
    model_config = ConfigDict(frozen=True, extra='forbid')
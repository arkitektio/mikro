from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel

class RefreshUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')
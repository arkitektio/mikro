from collections.abc import Iterable
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .documents import _fragment_ZarrUploadGrant
from .zarr_upload_grant import ZarrUploadGrant

class RequestZarrUploadInput(_DeferredModel):
    """No documentation"""
    shape: tuple[int, ...] | None = None
    chunks: tuple[int, ...] | None = None
    version: str | None = None

    @_signature_only
    def __init__(self, *, shape: 'Iterable[int] | None'=None, chunks: 'Iterable[int] | None'=None, version: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestZarrUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_zarr_upload: ZarrUploadGrant = Field(alias='requestZarrUpload')
    'Request an upload grant for a Zarr store'

    class Arguments(_DeferredModel):
        input: RequestZarrUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ZarrUploadGrant, 'mutation RequestZarrUpload($input: RequestZarrUploadInput!) {\n  requestZarrUpload(input: $input) {\n    ...ZarrUploadGrant\n    __typename\n  }\n}'))
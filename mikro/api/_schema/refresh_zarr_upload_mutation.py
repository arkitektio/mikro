from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_ZarrUploadGrant
from .refresh_upload_input import RefreshUploadInput
from .zarr_upload_grant import ZarrUploadGrant

class RefreshZarrUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_zarr_upload: ZarrUploadGrant = Field(alias='refreshZarrUpload')
    "Reissue upload credentials for a Zarr store whose upload is still in flight. A grant's credentials expire, and clients hold the session token as a static credential, so a write large enough to outlive its session dies partway through. This returns a fresh session against the same prefix so the write can carry on. Refuses a store that is already populated -- that is an overwrite, not a resumption"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ZarrUploadGrant, 'mutation RefreshZarrUpload($input: RefreshUploadInput!) {\n  refreshZarrUpload(input: $input) {\n    ...ZarrUploadGrant\n    __typename\n  }\n}'))
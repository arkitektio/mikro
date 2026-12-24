from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_KonnektionUploadGrant
from .konnektion_upload_grant import KonnektionUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshKonnektionUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_konnektion_upload: KonnektionUploadGrant = Field(alias='refreshKonnektionUpload')
    "Reissue upload credentials for a konnektion upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KonnektionUploadGrant, 'mutation RefreshKonnektionUpload($input: RefreshUploadInput!) {\n  refreshKonnektionUpload(input: $input) {\n    ...KonnektionUploadGrant\n    __typename\n  }\n}'))
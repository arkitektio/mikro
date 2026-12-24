from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_KulisseUploadGrant
from .kulisse_upload_grant import KulisseUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshKulisseUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_kulisse_upload: KulisseUploadGrant = Field(alias='refreshKulisseUpload')
    "Reissue upload credentials for a kulisse upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KulisseUploadGrant, 'mutation RefreshKulisseUpload($input: RefreshUploadInput!) {\n  refreshKulisseUpload(input: $input) {\n    ...KulisseUploadGrant\n    __typename\n  }\n}'))
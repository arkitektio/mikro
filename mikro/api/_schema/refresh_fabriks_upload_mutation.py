from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_FabriksUploadGrant
from .fabriks_upload_grant import FabriksUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshFabriksUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_fabriks_upload: FabriksUploadGrant = Field(alias='refreshFabriksUpload')
    "Reissue upload credentials for a fabriks upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_FabriksUploadGrant, 'mutation RefreshFabriksUpload($input: RefreshUploadInput!) {\n  refreshFabriksUpload(input: $input) {\n    ...FabriksUploadGrant\n    __typename\n  }\n}'))
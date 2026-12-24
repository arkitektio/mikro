from pydantic import Field
from .base import _DeferredModel
from .big_file_upload_grant import BigFileUploadGrant
from .documents import _fragment_BigFileUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshBigfileUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_bigfile_upload: BigFileUploadGrant = Field(alias='refreshBigfileUpload')
    "Reissue upload credentials for a bigfile upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_BigFileUploadGrant, 'mutation RefreshBigfileUpload($input: RefreshUploadInput!) {\n  refreshBigfileUpload(input: $input) {\n    ...BigFileUploadGrant\n    __typename\n  }\n}'))
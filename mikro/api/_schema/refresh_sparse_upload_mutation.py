from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_SparseUploadGrant
from .refresh_upload_input import RefreshUploadInput
from .sparse_upload_grant import SparseUploadGrant

class RefreshSparseUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_sparse_upload: SparseUploadGrant = Field(alias='refreshSparseUpload')
    'Reissue upload credentials for a sparse store whose upload is still in flight, for the reason `refreshZarrUpload` exists: three chunked arrays of a large matrix take long enough that a write can outlive its session token. Refuses a store that is already populated -- that is an overwrite, not a resumption'

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_SparseUploadGrant, 'mutation RefreshSparseUpload($input: RefreshUploadInput!) {\n  refreshSparseUpload(input: $input) {\n    ...SparseUploadGrant\n    __typename\n  }\n}'))
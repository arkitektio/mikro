from pydantic import BaseModel, Field
from .documents import _fragment_SparseUploadGrant
from .sparse_upload_grant import SparseUploadGrant

class RequestSparseUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_sparse_upload: SparseUploadGrant = Field(alias='requestSparseUpload')
    "Request an upload grant for a sparse store. The grant covers the whole prefix, so one request authorizes the group's metadata and all three of its arrays. It declares nothing about the matrix: the group states its encoding, shape and chunking, and the server reads them when the upload is finished"

    class Arguments(BaseModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_SparseUploadGrant, 'mutation RequestSparseUpload {\n  requestSparseUpload {\n    ...SparseUploadGrant\n    __typename\n  }\n}'))
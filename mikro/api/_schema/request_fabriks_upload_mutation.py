from pydantic import BaseModel, Field
from .documents import _fragment_FabriksUploadGrant
from .fabriks_upload_grant import FabriksUploadGrant

class RequestFabriksUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_fabriks_upload: FabriksUploadGrant = Field(alias='requestFabriksUpload')
    'Request an upload grant for a fabriks store. The grant covers the whole prefix, so one request authorizes the manifest, both catalogs and every level'

    class Arguments(BaseModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_FabriksUploadGrant, 'mutation RequestFabriksUpload {\n  requestFabriksUpload {\n    ...FabriksUploadGrant\n    __typename\n  }\n}'))
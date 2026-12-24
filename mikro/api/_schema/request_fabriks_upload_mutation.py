from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_FabriksUploadGrant
from .fabriks_upload_grant import FabriksUploadGrant

class RequestFabriksUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_fabriks_upload: FabriksUploadGrant = Field(alias='requestFabriksUpload')
    'Request an upload grant for a fabriks store. The grant covers the whole prefix, so one request authorizes the manifest, both catalogs and every level'

    class Arguments(_DeferredModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_FabriksUploadGrant, 'mutation RequestFabriksUpload {\n  requestFabriksUpload {\n    ...FabriksUploadGrant\n    __typename\n  }\n}'))
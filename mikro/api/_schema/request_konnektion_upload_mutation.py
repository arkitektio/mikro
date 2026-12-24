from pydantic import BaseModel, Field
from .documents import _fragment_KonnektionUploadGrant
from .konnektion_upload_grant import KonnektionUploadGrant

class RequestKonnektionUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_konnektion_upload: KonnektionUploadGrant = Field(alias='requestKonnektionUpload')
    'Request an upload grant for a konnektion store. The grant covers the whole prefix, so one request authorizes the manifest, both catalogs and every level'

    class Arguments(BaseModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_KonnektionUploadGrant, 'mutation RequestKonnektionUpload {\n  requestKonnektionUpload {\n    ...KonnektionUploadGrant\n    __typename\n  }\n}'))
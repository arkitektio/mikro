from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_MediaUploadGrant
from .media_upload_grant import MediaUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshMediaUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_media_upload: MediaUploadGrant = Field(alias='refreshMediaUpload')
    "Reissue upload credentials for a media upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_MediaUploadGrant, 'mutation RefreshMediaUpload($input: RefreshUploadInput!) {\n  refreshMediaUpload(input: $input) {\n    ...MediaUploadGrant\n    __typename\n  }\n}'))
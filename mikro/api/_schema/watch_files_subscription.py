from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_BigFileStore, _fragment_File
from .file import File

class WatchFilesSubscriptionFiles(_DeferredModel):
    typename: Literal['FileEvent'] = Field(alias='__typename', default='FileEvent', exclude=True)
    create: File | None = Field(default=None)
    delete: ID | None = Field(default=None)
    update: File | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class WatchFilesSubscription(_DeferredModel):
    """No documentation found for this operation."""
    files: WatchFilesSubscriptionFiles
    'Subscribe to real-time file updates'

    class Arguments(_DeferredModel):
        folder: ID | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, _fragment_File, 'subscription WatchFiles($folder: ID) {\n  files(folder: $folder) {\n    create {\n      ...File\n      __typename\n    }\n    delete\n    update {\n      ...File\n      __typename\n    }\n    __typename\n  }\n}'))
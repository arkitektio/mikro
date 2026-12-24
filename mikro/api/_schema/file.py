from mikro.traits import FileTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .big_file_store import BigFileStore
from .documents import _fragment_BigFileStore, _fragment_File

class File(FileTrait, MikroFetchable, _DeferredModel):
    """A file in its original format (e.g. a microscopy vendor file), stored in a BigFileStore. Files are the raw bytes that array datasets, table datasets and mesh collections are converted from."""
    __identifier__: ClassVar[Literal['@mikro/file']] = '@mikro/file'
    typename: Literal['File'] = Field(alias='__typename', default='File', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    store: BigFileStore
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, _fragment_File))
        name = 'File'
        type = 'File'
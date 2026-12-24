from mikro.scalars import ByteCount
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_KulisseStore

class KulisseStore(MikroFetchable, _DeferredModel):
    """A kulisse model: a device or scene model stored as one self-contained binary glTF. Everything here is read from the file when its upload is finished, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/kulissestore']] = '@mikro/kulissestore'
    typename: Literal['KulisseStore'] = Field(alias='__typename', default='KulisseStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    size_bytes: ByteCount | None = Field(default=None, alias='sizeBytes')
    'How many bytes the model holds, measured when its upload was finished. Null while unfinished'
    ref: str | None = Field(default=None)
    "`sha256:` and the hex digest of the model's exact bytes: what a blok decorating it names as `forModel`"
    bounds: Any | None = Field(default=None)
    "The box the default scene occupies, `{min: [x, y, z], max: [x, y, z]}` in the model's own coordinates. Null when nothing declares a box"
    nodes: tuple[str, ...] | None = Field(default=None)
    'The named nodes a blok can address'
    joints: Any | None = Field(default=None)
    'The joint table (`extras.arkitekt.joints`): name, node, type, axis, limit, mimic. Empty for a rigid model'
    warnings: tuple[str, ...] | None = Field(default=None)
    'What the reader noticed but did not refuse'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KulisseStore
        name = 'KulisseStore'
        type = 'KulisseStore'
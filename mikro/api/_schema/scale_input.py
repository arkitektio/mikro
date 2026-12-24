from collections.abc import Iterable
from mikro.scalars import ArrayCoercible, ArrayLike
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import ScaleMethod

class ScaleInput(_DeferredModel):
    """Input type for one pyramid level: the array backing it, how it was downsampled, and -- from a writer that knows -- where it sits in level 0's grid. Without `scale` and `translation` the level is read as a resize covering all of level 0"""
    level: int
    array: ArrayLike = Field(description='The array-like object to create the image from')
    scale_method: ScaleMethod | None = Field(validation_alias=AliasChoices('scale_method', 'scaleMethod'), serialization_alias='scaleMethod', default=None)
    scale: tuple[float, ...] | None = Field(default=None, description="This level's absolute scale per axis, in array order: level voxel i sits at scale * i + translation in level-0 voxels. Stated with `translation` or not at all. Checked against the shapes -- the level must hold floor or ceil of level 0's extent over the scale -- and needed whenever the shapes alone mislead: trimmed halvings (36 -> 18 -> 9 -> 4 is 8, not 36/4) and strides. Omitted, the level is read as a resize: scale shape_0 / shape_level, translation (scale - 1) / 2. A categorical axis takes 1")
    translation: tuple[float, ...] | None = Field(default=None, description="This level's offset per axis, in level-0 voxels and array order: where its voxel 0's centre sits. 0 for a stride (`[::2]` keeps voxel 0); (scale - 1) / 2 for a block reduction (a mean or max of 2 voxels is centred at 0.5). Stated with `scale` or not at all. A categorical axis takes 0")

    @_signature_only
    def __init__(self, *, level: 'int', array: 'ArrayCoercible', scale_method: 'ScaleMethod | None'=None, scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
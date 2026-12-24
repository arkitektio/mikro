from mikro.traits import TransformationTrait
from pydantic import ConfigDict, Field
from typing import ClassVar, Literal
from .base import _DeferredModel
from .enums import TransformKind
from .transformation_base import TransformationBase

class TransformationSteps(_DeferredModel):
    """One step of a SEQUENCE transformation: a kind and its parameters, in the axis order of the sequence's input. A step is not an edge -- it has no endpoints, no id and no history of its own -- so it is read here and refined nowhere: the sequence is the ingest's statement of a crop or a pyramid level, derived from the data's own shapes"""
    typename: Literal['TransformationStep'] = Field(alias='__typename', default='TransformationStep', exclude=True)
    kind: TransformKind
    'The kind of this step, which fixes which of the parameters below is read'
    scale: tuple[float, ...]
    "(SCALE) The per-axis factors, in the axis order of the sequence's input; empty on any other kind"
    translation: tuple[float, ...]
    "(TRANSLATION) The per-axis offsets, in the axis order of the sequence's input; empty on any other kind"
    affine: tuple[tuple[float, ...], ...]
    '(AFFINE / ROTATION) The matrix, M x (N+1), rows outermost; empty on any other kind'
    reason: str | None = Field(default=None)
    '(UNMAPPABLE) Why nothing corresponds, if the author said'
    model_config = ConfigDict(frozen=True)

class TransformationSequenceTransformation(TransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)
    steps: tuple[TransformationSteps, ...]
    "The steps, applied first to last, each in the axis order of this edge's input. Composing them is composing the edge"
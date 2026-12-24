from mikro.traits import MikroFetchable, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_LensPlacement
from .enums import PlacementValidity, TransformKind

class LensPlacementAffine(_DeferredModel):
    """A whole placement path composed into one affine map, labelled with the axes it is written over. `matrix` is M x (N+1) with rows outermost -- the same layout an AffineTransformation's `affine` uses -- its columns in `inputAxes` order and its last column the translation. **`outputAxes` names only the destination axes the path actually constrains**: a (c,y,x) dataset registered on (y,x) into a (t,z,y,x) world gets two rows, not four, because the registration says nothing about t and z and a zero row there would pin the data at their origin rather than leave it unstated. `total` is whether the map covers every destination axis"""
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    model_config = ConfigDict(frozen=True)

class LensPlacementPathTransformationBase(_DeferredModel):
    id: ID
    kind: TransformKind
    model_config = ConfigDict(frozen=True)

class LensPlacementPathTransformationBaseAffineTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class LensPlacementPathTransformationBaseByDimensionTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class LensPlacementPathTransformationBaseIdentityTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class LensPlacementPathTransformationBaseMapAxisTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class LensPlacementPathTransformationBaseRotationTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class LensPlacementPathTransformationBaseScaleTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class LensPlacementPathTransformationBaseSequenceTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class LensPlacementPathTransformationBaseTranslationTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class LensPlacementPathTransformationBaseUnmappableTransformation(LensPlacementPathTransformationBase, TransformationTrait, _DeferredModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class LensPlacementPathTransformationBaseCatchAll(LensPlacementPathTransformationBase, _DeferredModel):
    """Catch all class for LensPlacementPathTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class LensPlacementPath(_DeferredModel):
    """One step of a placement path: a transformation edge, plus whether it is traversed against its stored direction. Each step carries its own map, its own `validity` and its own `invariance`, which is what this shape is for -- a client that only wants the composed answer should ask the layer for `asAffine` instead of composing these itself"""
    typename: Literal['PlacementStep'] = Field(alias='__typename', default='PlacementStep', exclude=True)
    inverted: bool
    'True when the edge is traversed output-to-input, so its map must be inverted before composing. Only ever set on a step that has an inverse -- a rank-changing edge and a warp field are never offered backwards'
    transformation: Annotated[LensPlacementPathTransformationBaseAffineTransformation | LensPlacementPathTransformationBaseByDimensionTransformation | LensPlacementPathTransformationBaseIdentityTransformation | LensPlacementPathTransformationBaseMapAxisTransformation | LensPlacementPathTransformationBaseRotationTransformation | LensPlacementPathTransformationBaseScaleTransformation | LensPlacementPathTransformationBaseSequenceTransformation | LensPlacementPathTransformationBaseTranslationTransformation | LensPlacementPathTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | LensPlacementPathTransformationBaseCatchAll
    'The transformation edge this step walks along'
    model_config = ConfigDict(frozen=True)

class LensPlacement(MikroFetchable, _DeferredModel):
    """Where points of a source land on a lens -- an annotation's vertices, a dataset's voxels: the route from the source's space to the lens' space, and that route composed"""
    typename: Literal['LensPlacement'] = Field(alias='__typename', default='LensPlacement', exclude=True)
    columns: tuple[str, ...]
    "The source axes a point carries, in order: an annotation's vertex components (its `coordinates` give the pinned rest), or every axis of a dataset"
    validity: PlacementValidity
    'The weakest validity on the path'
    problem: str | None = Field(default=None)
    'Why the path does not compose (a singular step walked backwards, a key), naming the edge'
    affine: LensPlacementAffine | None = Field(default=None)
    "The path composed: columns in the source space's axis order, rows in the lens'. Null exactly when `problem` says why"
    path: tuple[LensPlacementPath, ...]
    "Forward into the nearest space both reach, then back out to the lens. Empty when the source lives in the lens' own space"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_LensPlacement
        name = 'LensPlacement'
        type = 'LensPlacement'
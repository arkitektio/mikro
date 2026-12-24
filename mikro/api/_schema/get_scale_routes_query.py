from mikro.traits import CoordinateSystemTrait, MikroFetchable, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ScaleRoute, _fragment_Transformation, _fragment_TransformationPart
from .transformation_affine_transformation import TransformationAffineTransformation
from .transformation_by_dimension_transformation import TransformationByDimensionTransformation
from .transformation_catch import TransformationCatch
from .transformation_identity_transformation import TransformationIdentityTransformation
from .transformation_map_axis_transformation import TransformationMapAxisTransformation
from .transformation_rotation_transformation import TransformationRotationTransformation
from .transformation_scale_transformation import TransformationScaleTransformation
from .transformation_sequence_transformation import TransformationSequenceTransformation
from .transformation_translation_transformation import TransformationTranslationTransformation
from .transformation_unmappable_transformation import TransformationUnmappableTransformation

class ScaleRouteRouteBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class ScaleRouteRouteBaseAffineTransformation(TransformationAffineTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class ScaleRouteRouteBaseByDimensionTransformation(TransformationByDimensionTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class ScaleRouteRouteBaseIdentityTransformation(TransformationIdentityTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class ScaleRouteRouteBaseMapAxisTransformation(TransformationMapAxisTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class ScaleRouteRouteBaseRotationTransformation(TransformationRotationTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class ScaleRouteRouteBaseScaleTransformation(TransformationScaleTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class ScaleRouteRouteBaseSequenceTransformation(TransformationSequenceTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class ScaleRouteRouteBaseTranslationTransformation(TransformationTranslationTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class ScaleRouteRouteBaseUnmappableTransformation(TransformationUnmappableTransformation, ScaleRouteRouteBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class ScaleRouteRouteBaseCatchAll(TransformationCatch, ScaleRouteRouteBase, _DeferredModel):
    """Catch all class for ScaleRouteRouteBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ScaleRoute(MikroFetchable, _DeferredModel):
    """A lens' voxel size in one physical space it reaches with the edges: one of the first spaces on its way whose axes all carry units, by the best route there. Several can be reached and they can disagree -- an imported pixel size and a later calibration -- so each is listed, and exactly one is `canonical`: the best by the ranking placements use (the weakest `validity` on the route, highest first; then fewest hops; then the oldest edges). So a MANUAL calibration outranks the INFERRED one a converter read from the file, and a VALIDATED one outranks both. Nothing about it is stored: the edges decide"""
    typename: Literal['VoxelSize'] = Field(alias='__typename', default='VoxelSize', exclude=True)
    canonical: bool
    "Whether this is the lens' one voxel size, the one `ArrayLens.voxelSize` answers"
    problem: str | None = Field(default=None)
    'Why this route cannot be a calibration -- it relates a SPACE axis to another kind of axis, measures space in arbitrary units, or does not compose -- or null. A route with a problem is never canonical'
    system: CoordinateSystem
    'The physical space'
    route: tuple[Annotated[ScaleRouteRouteBaseAffineTransformation | ScaleRouteRouteBaseByDimensionTransformation | ScaleRouteRouteBaseIdentityTransformation | ScaleRouteRouteBaseMapAxisTransformation | ScaleRouteRouteBaseRotationTransformation | ScaleRouteRouteBaseScaleTransformation | ScaleRouteRouteBaseSequenceTransformation | ScaleRouteRouteBaseTranslationTransformation | ScaleRouteRouteBaseUnmappableTransformation, Field(discriminator='typename')] | ScaleRouteRouteBaseCatchAll, ...]
    "The edges of the route, from the lens' own space to this one"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_ScaleRoute))
        name = 'ScaleRoute'
        type = 'VoxelSize'

class GetScaleRoutesQueryCoordinateSystem(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    voxel_sizes: tuple[ScaleRoute, ...] = Field(alias='voxelSizes')
    'Every physical space this space reaches with the edges, each by its best route and with the size one step along each axis measures there, canonical first -- ranked as `ArrayLens.voxelSizes` ranks them (the weakest validity on the route, then fewest hops), so a calibration several steps away is found. Empty for a space that is itself physical, or that reaches none'
    model_config = ConfigDict(frozen=True)

class GetScaleRoutesQuery(_DeferredModel):
    """ Every physical space a grid reaches, the server's choice marked `canonical`."""
    coordinate_system: GetScaleRoutesQueryCoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(_DeferredModel):
        system: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_ScaleRoute, 'query GetScaleRoutes($system: ID!) {\n  coordinateSystem(id: $system) {\n    id\n    voxelSizes {\n      ...ScaleRoute\n      __typename\n    }\n    __typename\n  }\n}'))
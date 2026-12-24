from mikro.traits import TransformationTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_TransformationPart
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

class GetCoordinateGraphQueryCoordinateGraphTransformationsBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseAffineTransformation(TransformationAffineTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseByDimensionTransformation(TransformationByDimensionTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseIdentityTransformation(TransformationIdentityTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseMapAxisTransformation(TransformationMapAxisTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseRotationTransformation(TransformationRotationTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseScaleTransformation(TransformationScaleTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseSequenceTransformation(TransformationSequenceTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseTranslationTransformation(TransformationTranslationTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseUnmappableTransformation(TransformationUnmappableTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseCatchAll(TransformationCatch, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, _DeferredModel):
    """Catch all class for GetCoordinateGraphQueryCoordinateGraphTransformationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetCoordinateGraphQueryCoordinateGraph(_DeferredModel):
    """The connected component of the coordinate graph around one system: every coordinate system it relates to, and every edge between them. Reachability is undirected -- an edge pointing *into* the system you started from (the edge into a physical space, say) relates to it just as much as one pointing out -- but every edge is returned in its true stored direction, so composing a path is still the client's job and still needs the inversions flagged"""
    typename: Literal['CoordinateGraph'] = Field(alias='__typename', default='CoordinateGraph', exclude=True)
    root: CoordinateSystem
    'The coordinate system the walk started from'
    systems: tuple[CoordinateSystem, ...]
    'Every coordinate system reachable from the root, the root included, ordered by ID'
    transformations: tuple[Annotated[GetCoordinateGraphQueryCoordinateGraphTransformationsBaseAffineTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseByDimensionTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseIdentityTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseMapAxisTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseRotationTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseScaleTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseSequenceTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseTranslationTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseUnmappableTransformation, Field(discriminator='typename')] | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseCatchAll, ...]
    "Every edge with both endpoints in `systems`, ordered by ID. A SEQUENCE's steps are part of their edge, not edges of their own"
    model_config = ConfigDict(frozen=True)

class GetCoordinateGraphQuery(_DeferredModel):
    """No documentation found for this operation."""
    coordinate_graph: GetCoordinateGraphQueryCoordinateGraph = Field(alias='coordinateGraph')
    "Walk the coordinate graph out from one system: every coordinate system it reaches and every edge between them. Reachability is undirected (an edge pointing into the system relates to it as much as one pointing out), the edges keep their true direction, and nothing is composed -- what the list queries cannot answer is 'which edges relate to *this* one', because relatedness is transitive and a filter is not"

    class Arguments(_DeferredModel):
        coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
        max_depth: int | None = Field(validation_alias=AliasChoices('max_depth', 'maxDepth'), serialization_alias='maxDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_Transformation, 'query GetCoordinateGraph($coordinateSystem: ID!, $maxDepth: Int) {\n  coordinateGraph(coordinateSystem: $coordinateSystem, maxDepth: $maxDepth) {\n    root {\n      ...CoordinateSystem\n      __typename\n    }\n    systems {\n      ...CoordinateSystem\n      __typename\n    }\n    transformations {\n      ...Transformation\n      __typename\n    }\n    __typename\n  }\n}'))
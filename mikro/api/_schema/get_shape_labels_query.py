from mikro.traits import DatasetTrait, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .annotation import Annotation
from .base import _DeferredModel
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem

class GetShapeLabelsQueryArrayDatasetDerivedFromShapes(_DeferredModel):
    """One shape a derivation edge names, and the label value it became"""
    typename: Literal['DerivationShape'] = Field(alias='__typename', default='DerivationShape', exclude=True)
    label: int | None = Field(default=None)
    "The value the shape's voxels carry in the derived data; null when the data was only computed along or within it"
    annotation: Annotation | None = Field(default=None)
    'The shape; null once it is deleted'
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBase(_DeferredModel):
    shapes: tuple[GetShapeLabelsQueryArrayDatasetDerivedFromShapes, ...]
    "(derivation edges into an annotation collection's space) The shapes this data was computed from: the ROI a crop was cut to, the path an image was straightened along (no label), or the shapes whose ids a label map carries (each with its label). Empty on every other edge. A record of the act and no part of the map"
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseAffineTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseByDimensionTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseIdentityTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseMapAxisTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseRotationTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseScaleTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseSequenceTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseTranslationTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseUnmappableTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseCatchAll(GetShapeLabelsQueryArrayDatasetDerivedFromBase, _DeferredModel):
    """Catch all class for GetShapeLabelsQueryArrayDatasetDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetShapeLabelsQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    derived_from: tuple[Annotated[GetShapeLabelsQueryArrayDatasetDerivedFromBaseAffineTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseByDimensionTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseIdentityTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseMapAxisTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseRotationTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseScaleTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseSequenceTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseTranslationTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | GetShapeLabelsQueryArrayDatasetDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "The edges from this dataset's pixel grid back into the lenses it was computed from, when it is a derived dataset: one for a deconvolution or a resample, several for a fusion of channels or tiles. Empty for a dataset that was acquired rather than derived. The order is the priority its creator declared: the first edge is the primary parent, the one that places the dataset. They are edges, not labels: each carries the map itself, so a client can compose it -- and they are why a derived dataset inherits its sources' placements instead of needing its own registration"
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQuery(_DeferredModel):
    """ Which shape each label value of a label map is: the members of its derivation edges."""
    array_dataset: GetShapeLabelsQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'query GetShapeLabels($id: ID!) {\n  arrayDataset(id: $id) {\n    derivedFrom {\n      shapes {\n        label\n        annotation {\n          ...Annotation\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'))
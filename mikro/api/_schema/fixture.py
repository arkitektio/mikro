from datetime import datetime
from mikro.scalars import DerivationKey
from mikro.traits import MikroFetchable, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Fixture, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_TransformationPart, _fragment_Window
from .fixture_lens import FixtureLens
from .kulisse_store import KulisseStore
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

class FixtureDerivedFromBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class FixtureDerivedFromBaseAffineTransformation(TransformationAffineTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class FixtureDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class FixtureDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class FixtureDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class FixtureDerivedFromBaseRotationTransformation(TransformationRotationTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class FixtureDerivedFromBaseScaleTransformation(TransformationScaleTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class FixtureDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class FixtureDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class FixtureDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, FixtureDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class FixtureDerivedFromBaseCatchAll(TransformationCatch, FixtureDerivedFromBase, _DeferredModel):
    """Catch all class for FixtureDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Fixture(MikroFetchable, _DeferredModel):
    """A piece of hardware around the sample -- a coverslip, a dish, a holder -- stored as one binary glTF. Ask its `store` for an `accessGrant` and load the file whole; its space's axes carry the units its vertices are in"""
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    bounds: Any | None = Field(default=None)
    "The model's axis-aligned bounding box in its own space, as `{min: [x, y, z], max: [x, y, z]}` in the axes' order and unit, read from the file's accessor bounds at registration. Null when the file declares none"
    created_at: datetime = Field(alias='createdAt')
    'When the model was registered'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The unit-carrying coordinate system the model's vertices are expressed in. Its axes carry the unit the exporter wrote, so an IDENTITY registration into a micrometre world converts by the units"
    store: KulisseStore
    'The kulisse store holding the model: one self-contained binary glTF and what it says about itself (nodes, joints, bounds). Ask it for an `accessGrant` and fetch the file whole: a viewer loads a model in one request'
    full_lens: FixtureLens | None = Field(default=None, alias='fullLens')
    'The lens that selects this whole model: what a layer draws through, and the handle to pass wherever a `Lens` is asked for. Every model is created with one'
    derived_from: tuple[Annotated[FixtureDerivedFromBaseAffineTransformation | FixtureDerivedFromBaseByDimensionTransformation | FixtureDerivedFromBaseIdentityTransformation | FixtureDerivedFromBaseMapAxisTransformation | FixtureDerivedFromBaseRotationTransformation | FixtureDerivedFromBaseScaleTransformation | FixtureDerivedFromBaseSequenceTransformation | FixtureDerivedFromBaseTranslationTransformation | FixtureDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | FixtureDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this model's space back into data it was made from, in declared order. Usually empty: a model of hardware derives from nothing and is placed by a registration instead"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_Window, _fragment_CoordinateSystem, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_Fixture))
        name = 'Fixture'
        type = 'Fixture'
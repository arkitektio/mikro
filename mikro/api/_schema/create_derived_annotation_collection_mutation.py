from collections.abc import Iterable
from mikro.scalars import AxisName, DerivationKey
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .annotation_collection import AnnotationCollection
from .axis_input import AxisInput
from .base import GraphQLDefault, _signature_only
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Annotation, _fragment_AnnotationCollection, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem

class CreateDerivedAnnotationCollectionInput(BaseModel):
    """Input for creating an annotation collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateAnnotationCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    description: str | None = None
    axes: tuple[AxisInput, ...]

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', description: 'str | None'=None, axes: 'Iterable[AxisInput | AxisName]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedAnnotationCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_annotation_collection: AnnotationCollection = Field(alias='createDerivedAnnotationCollection')
    "Create an annotation collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived annotation collection; `createAnnotationCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        input: CreateDerivedAnnotationCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_Annotation, _fragment_CoordinateSystem, _fragment_AnnotationCollection, 'mutation CreateDerivedAnnotationCollection($input: CreateDerivedAnnotationCollectionInput!) {\n  createDerivedAnnotationCollection(input: $input) {\n    ...AnnotationCollection\n    __typename\n  }\n}'))
CreateDerivedAnnotationCollectionInput.model_rebuild()
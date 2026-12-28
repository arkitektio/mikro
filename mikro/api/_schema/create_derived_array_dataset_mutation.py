from collections.abc import Iterable
from mikro.scalars import ArrayCoercible, ArrayLike, AxisName, DerivationKey
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .array_dataset import ArrayDataset
from .axis_input import AxisInput
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .coordinate_anchor_input import CoordinateAnchorInput
from .derived_from_input import DerivedFromInput
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore
from .scale_input import ScaleInput

class CreateDerivedArrayDatasetInput(_DeferredModel):
    """Input type for creating an array dataset computed from other data. It has no name of its own -- it is named `<primary source> › <key>` and filed with its primary source -- and says what its app calls it through `key`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    data: ArrayLike
    scales: Annotated[tuple['ScaleInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    key: DerivationKey
    axes: tuple[AxisInput, ...]
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, data: 'ArrayCoercible', scales: 'Iterable[ScaleInput]'=..., key: 'DerivationKey', axes: 'Iterable[AxisInput | AxisName]', anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedArrayDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_derived_array_dataset: ArrayDataset = Field(alias='createDerivedArrayDataset')
    "Create a dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived array dataset. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(_DeferredModel):
        input: CreateDerivedArrayDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'mutation CreateDerivedArrayDataset($input: CreateDerivedArrayDatasetInput!) {\n  createDerivedArrayDataset(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'))
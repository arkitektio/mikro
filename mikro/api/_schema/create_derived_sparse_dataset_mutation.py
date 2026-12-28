from collections.abc import Iterable
from mikro.scalars import DerivationKey, SporadikCoercible, SporadikLike
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .coordinate_anchor_input import CoordinateAnchorInput
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, _fragment_SparseStore
from .sparse_axis_input import SparseAxisInput
from .sparse_dataset import SparseDataset

class CreateDerivedSparseDatasetInput(_DeferredModel):
    """Input for creating a sparse dataset computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateSparseDatasetInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: SporadikLike
    axes: Annotated[tuple['SparseAxisInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    description: str | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'SporadikCoercible', axes: 'Iterable[SparseAxisInput]'=..., description: 'str | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedSparseDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_derived_sparse_dataset: SparseDataset = Field(alias='createDerivedSparseDataset')
    "Create a sparse dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived sparse dataset; `createSparseDataset` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(_DeferredModel):
        input: CreateDerivedSparseDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_SparseStore, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, 'mutation CreateDerivedSparseDataset($input: CreateDerivedSparseDatasetInput!) {\n  createDerivedSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'))
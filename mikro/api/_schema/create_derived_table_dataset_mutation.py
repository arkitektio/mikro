from collections.abc import Iterable
from mikro.scalars import DerivationKey, ParquetCoercible, ParquetLike
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .column_input import ColumnInput
from .coordinate_anchor_input import CoordinateAnchorInput
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .table_dataset import TableDataset

class CreateDerivedTableDatasetInput(_DeferredModel):
    """Input for creating a table dataset computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateTableDatasetInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    data: ParquetLike
    columns: Annotated[tuple[ColumnInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    description: str | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', data: 'ParquetCoercible', columns: 'Iterable[ColumnInput]'=..., description: 'str | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedTableDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_derived_table_dataset: TableDataset = Field(alias='createDerivedTableDataset')
    "Create a table dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived table dataset; `createTableDataset` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(_DeferredModel):
        input: CreateDerivedTableDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'mutation CreateDerivedTableDataset($input: CreateDerivedTableDatasetInput!) {\n  createDerivedTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'))
from collections.abc import Iterable
from mikro.scalars import SporadikCoercible, SporadikLike
from mikro.traits import CreateSparseDatasetTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, _fragment_SparseStore
from .source_file_input import SourceFileInput
from .sparse_axis_input import SparseAxisInput
from .sparse_dataset import SparseDataset

class CreateSparseDatasetInput(CreateSparseDatasetTrait, _DeferredModel):
    """Create a sparse dataset from one uploaded sparse store, which holds the matrix in one or more layouts. A sparse matrix is a grid of numbers with no row labels and no column labels, so **every axis says what its positions are** through its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows they are. Carried on the axis, identified-exactly-once is a property of this input rather than a rule the server enforces. Nothing about the matrix itself is declared: the spec, shape, each layout's encoding and its chunking were read from the store when its upload was finished, and are checked against these axes rather than taken from them"""
    name: str
    store: SporadikLike
    axes: Annotated[tuple['SparseAxisInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    description: str | None = None
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', store: 'SporadikCoercible', axes: 'Iterable[SparseAxisInput]'=..., description: 'str | None'=None, folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSparseDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_sparse_dataset: SparseDataset = Field(alias='createSparseDataset')
    "Create a sparse dataset from one uploaded sparse store, which holds the matrix in one or more layouts. A sparse matrix is a grid of numbers with no row labels and no column labels, so **every axis says what its positions are** through its own `identifiedBy` -- a source whose own contents are the ids (which authors a FIELD edge, and is what makes the matrix reachable from a layer over that source), or the table whose rows they are (which authors a foreign key and no edge). Carried on the axis, identified-exactly-once is a property of the input rather than a rule this enforces. Nothing about the matrix itself is declared: the spec, the shape, each layout's encoding and its chunking were read from the store when its upload was finished, and are checked against these axes rather than taken from them"

    class Arguments(_DeferredModel):
        input: CreateSparseDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_SparseStore, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, 'mutation CreateSparseDataset($input: CreateSparseDatasetInput!) {\n  createSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'))
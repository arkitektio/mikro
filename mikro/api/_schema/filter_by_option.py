from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, MikroFetchable, SparseDatasetTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .column_option_join_step import ColumnOptionJoinStep
from .documents import _fragment_ColumnOptionJoinStep, _fragment_FilterByOption
from .enums import ColumnControl, ColumnRole

class FilterByOptionTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class FilterByOptionSparseDataset(SparseDatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class FilterByOptionColumn(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    name: str
    dtype: str
    role: ColumnRole
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class FilterByOption(MikroFetchable, _DeferredModel):
    """One column a layer may be filtered by, and how it is reached. The same set the colour-options query returns, under the name that reads right where a rule is being authored: both pickers turn on the same measure-vs-categorical split, so the candidates are one answer and this is the second way to ask for it. Every option returned is one the mutation that publishes the picker accepts -- `createMeshLayer(filterBys:)` over a collection, `createLabelLayer(render: {filterBys: ...})` over a lens"""
    typename: Literal['FilterByOption'] = Field(alias='__typename', default='FilterByOption', exclude=True)
    table: FilterByOptionTable | None = Field(default=None)
    "The table the value is read from. With an empty `joinPath` this is a table the source's ids key directly"
    sparse_dataset: FilterByOptionSparseDataset | None = Field(default=None, alias='sparseDataset')
    '(SPARSE) The matrix one slice of which is read, instead of a table column. Present exactly when `table` and `column` are null -- an option is one or the other, never both'
    axes: tuple[str, ...]
    "(SPARSE) The axes a position is named along -- the ones the matrix identifies itself, never the one the source's ids index. **Name a position along every one of them**: a rank-two matrix has one, a rank-three matrix two, and a lens that pins a different set is refused. **One option per matrix, never per position**: a matrix with 19 059 features has 19 059 of those, and the picker offers the axes while the client picks the positions out of the tables they reference, which it already holds access grants for. Offered when at least one of these axes has a stored layout, which is what makes the read one contiguous slice rather than a scan"
    graph_attribute: str | None = Field(default=None, alias='graphAttribute')
    '(GRAPH, network collections only) A per-node value the collection itself carries, exactly as on `ColorByOption`. Present exactly when `table`, `column` and `sparseDataset` are all null. Pass it back as `filterBys[].attribute` with `kind: GRAPH`; always MEASURE, so the rule is `min`/`max` bounds, and it hides individual nodes and segments rather than whole objects'
    column: FilterByOptionColumn | None = Field(default=None)
    'The column the rule is written against. Its `name` is what `filterBys` takes, and its `unit` is the unit a `min`/`max` bound is stated in'
    control: ColumnControl
    'Which rule this column admits, derived from its role by the same rule the write path enforces: MEASURE takes a `min`/`max` bound, CATEGORICAL an explicit `values` set. Passing the wrong one is refused at the boundary'
    join_path: tuple[ColumnOptionJoinStep, ...] = Field(alias='joinPath')
    'The `references` hops from the table the ids land in to `table`. Empty is the direct case. Pass it back verbatim as `filterBys[].joinPath` to write a rule against this column'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_FilterByOption))
        name = 'FilterByOption'
        type = 'FilterByOption'
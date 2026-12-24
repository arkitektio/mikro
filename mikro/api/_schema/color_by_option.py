from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, MikroFetchable, SparseDatasetTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .column_option_join_step import ColumnOptionJoinStep
from .documents import _fragment_ColorByOption, _fragment_ColumnOptionJoinStep
from .enums import ColumnControl, ColumnRole, GraphTarget

class ColorByOptionTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColorByOptionSparseDataset(SparseDatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColorByOptionColumn(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    name: str
    dtype: str
    role: ColumnRole
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ColorByOption(MikroFetchable, _DeferredModel):
    """One column a layer may be coloured or filtered by, and how it is reached. Both pickers read the same options: `colorBys` and `filterBys` turn on the same measure-vs-categorical split, so two lists would be two copies of one answer. Every option returned is one the mutation that publishes the picker accepts -- `createMeshLayer` over a collection, `createLabelLayer` over a lens -- and every column it omits is one that mutation refuses; that invariant is why this exists rather than a client filtering `attributePlans`, which walks a different set"""
    typename: Literal['ColorByOption'] = Field(alias='__typename', default='ColorByOption', exclude=True)
    table: ColorByOptionTable | None = Field(default=None)
    "The table the value is read from. With an empty `joinPath` this is a table the source's ids key directly"
    sparse_dataset: ColorByOptionSparseDataset | None = Field(default=None, alias='sparseDataset')
    '(SPARSE) The matrix one slice of which is read, instead of a table column. Present exactly when `table` and `column` are null -- an option is one or the other, never both'
    axes: tuple[str, ...]
    "(SPARSE) The axes a position is named along -- the ones the matrix identifies itself, never the one the source's ids index. **Name a position along every one of them**: a rank-two matrix has one, a rank-three matrix two, and a lens that pins a different set is refused. **One option per matrix, never per position**: a matrix with 19 059 features has 19 059 of those, and the picker offers the axes while the client picks the positions out of the tables they reference, which it already holds access grants for. Offered when at least one of these axes has a stored layout, which is what makes the read one contiguous slice rather than a scan"
    graph_attribute: str | None = Field(default=None, alias='graphAttribute')
    "(GRAPH, network collections only) A per-node value the collection itself carries: a name its manifest declares -- strahler, degree, depth, component, a writer's own column -- or `radius` when the encoding carries one. Present exactly when `table`, `column` and `sparseDataset` are all null. Pass it back as `colorBys[].attribute` with `kind: GRAPH`; always MEASURE, and the one option kind whose values are per node rather than per object"
    target: GraphTarget | None = Field(default=None)
    "(network collections only) Which row set this option's values belong to. Null is per-object -- every option every other source offers. NODE/EDGE on a graph attribute or on a column of a table whose axes are node-identified (`NETWORK_COLLECTION_NODES`), where it is derived from the table's own shape -- one node axis is per-node, two are per-edge. Informational on the way back in: the mutation re-derives and stamps it, so a caller never sends it on a COLUMN entry"
    column: ColorByOptionColumn | None = Field(default=None)
    'The column holding the value. Its `name` is what `colorBys`/`filterBys` take, and its `role`, `unit` and `dtype` are declared on the table'
    control: ColumnControl
    'Which control this column admits, derived from its role by the same rule the write path enforces: MEASURE takes a colormap and a `min`/`max` range, CATEGORICAL an explicit colour map and a `values` set'
    join_path: tuple[ColumnOptionJoinStep, ...] = Field(alias='joinPath')
    "The `references` hops from the table the source's ids land in to `table`. Empty is the direct case. Pass it back verbatim as `colorBys[].joinPath` to select this option"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_ColorByOption))
        name = 'ColorByOption'
        type = 'ColorByOption'
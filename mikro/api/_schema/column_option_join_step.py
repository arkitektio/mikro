from mikro.traits import HasParquestStoreTrait, MikroFetchable, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ColumnOptionJoinStep

class ColumnOptionJoinStepTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColumnOptionJoinStepColumn(_DeferredModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    model_config = ConfigDict(frozen=True)

class ColumnOptionJoinStep(MikroFetchable, _DeferredModel):
    """One hop of a join path: the column whose values identify rows of the next table"""
    typename: Literal['ColumnOptionJoinStep'] = Field(alias='__typename', default='ColumnOptionJoinStep', exclude=True)
    table: ColumnOptionJoinStepTable
    'The table this hop stands in'
    column: ColumnOptionJoinStepColumn
    'The column of it whose `references` identifies rows of the next table'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ColumnOptionJoinStep
        name = 'ColumnOptionJoinStep'
        type = 'ColumnOptionJoinStep'
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .coordinate_input import CoordinateInput
from .documents import _fragment_ElementConfig, _fragment_Imaging, _fragment_InstrumentPart, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_PartNominal, _fragment_PathPiece, _fragment_ReadoutAt, _fragment_RecordedInstrument, _fragment_SettingAt
from .readout_at import ReadoutAt
from .recorded_instrument import RecordedInstrument

class GetTableStateAtQueryTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    recorded_with: RecordedInstrument | None = Field(default=None, alias='recordedWith')
    'The instrument it was recorded with: every part, and what goes between them. Others can be recorded with it too. Null when nobody said, and on a table computed from other data: ask what it was computed from'
    recording_at: tuple[ReadoutAt, ...] = Field(alias='recordingAt')
    'Every read that made the rows at one position of the counted coordinate columns, with what was held meanwhile and which way the light went. A column whose values were measured is no position: the row says it itself'
    model_config = ConfigDict(frozen=True)

class GetTableStateAtQuery(_DeferredModel):
    """ Every read that made the rows at one position, with the instrument: `table.state_at`."""
    table_dataset: GetTableStateAtQueryTableDataset = Field(alias='tableDataset')
    'Get a single table dataset by ID'

    class Arguments(_DeferredModel):
        id: ID
        at: list[CoordinateInput]

    class Meta:
        document = '\n\n'.join((_fragment_ElementConfig, _fragment_Nominal, _fragment_NominalBasis, _fragment_PartNominal, _fragment_PathPiece, _fragment_Imaging, _fragment_InstrumentPart, _fragment_LightPath, _fragment_SettingAt, _fragment_ReadoutAt, _fragment_RecordedInstrument, 'query GetTableStateAt($id: ID!, $at: [CoordinateInput!]!) {\n  tableDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedInstrument\n      __typename\n    }\n    recordingAt(at: $at) {\n      ...ReadoutAt\n      __typename\n    }\n    __typename\n  }\n}'))
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_Claim, _fragment_InstrumentPart, _fragment_KeptPositions, _fragment_NominalBasis, _fragment_PartNominal, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedInstrument, _fragment_Recording, _fragment_StatedSettings
from .recorded_instrument import RecordedInstrument
from .recording import Recording

class GetTableRecordingQueryTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    recorded_with: RecordedInstrument | None = Field(default=None, alias='recordedWith')
    'The instrument it was recorded with: every part, and what goes between them. Others can be recorded with it too. Null when nobody said, and on a table computed from other data: ask what it was computed from'
    recording: Recording | None = Field(default=None)
    'How it was recorded: what was held, repeated and read, and when. Null when nobody said'
    model_config = ConfigDict(frozen=True)

class GetTableRecordingQuery(_DeferredModel):
    """ How a table was recorded: what with, what was held, repeated and read, and when."""
    table_dataset: GetTableRecordingQueryTableDataset = Field(alias='tableDataset')
    'Get a single table dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_NominalBasis, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_PartNominal, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_InstrumentPart, _fragment_RecordedBlock, _fragment_RecordedInstrument, _fragment_Recording, 'query GetTableRecording($id: ID!) {\n  tableDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedInstrument\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))
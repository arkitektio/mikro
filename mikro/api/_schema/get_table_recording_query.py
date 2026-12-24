from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_Claim, _fragment_ElementConfig, _fragment_KeptPositions, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_Part, _fragment_PathPiece, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, _fragment_StatedSettings
from .recorded_with import RecordedWith
from .recording import Recording

class GetTableRecordingQueryTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    recorded_with: RecordedWith | None = Field(default=None, alias='recordedWith')
    'What it was recorded with: every part, and how they were connected. Null when nobody said, and on a table computed from other data: ask what it was computed from'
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
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_ElementConfig, _fragment_Nominal, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_LightPath, _fragment_Part, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, 'query GetTableRecording($id: ID!) {\n  tableDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedWith\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))
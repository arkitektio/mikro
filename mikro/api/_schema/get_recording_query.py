from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_Claim, _fragment_ElementConfig, _fragment_KeptPositions, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_Part, _fragment_PathPiece, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, _fragment_StatedSettings
from .recorded_with import RecordedWith
from .recording import Recording

class GetRecordingQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recorded_with: RecordedWith | None = Field(default=None, alias='recordedWith')
    'What it was recorded with: every part, and how they were connected. Null when nobody said, and on data computed from other data: ask what it was computed from'
    recording: Recording | None = Field(default=None)
    'How it was recorded: what was held, repeated and read, and when. Null when nobody said'
    model_config = ConfigDict(frozen=True)

class GetRecordingQuery(_DeferredModel):
    """ What a dataset was recorded with, and how."""
    array_dataset: GetRecordingQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_ElementConfig, _fragment_Nominal, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_LightPath, _fragment_Part, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, 'query GetRecording($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedWith\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))
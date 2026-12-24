from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_Claim, _fragment_InstrumentPart, _fragment_KeptPositions, _fragment_NominalBasis, _fragment_PartNominal, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedInstrument, _fragment_Recording, _fragment_StatedSettings
from .recorded_instrument import RecordedInstrument
from .recording import Recording

class GetRecordingQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recorded_with: RecordedInstrument | None = Field(default=None, alias='recordedWith')
    'The instrument it was recorded with: every part, and what goes between them. Others can be recorded with it too. Null when nobody said, and on data computed from other data: ask what it was computed from'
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
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_NominalBasis, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_PartNominal, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_InstrumentPart, _fragment_RecordedBlock, _fragment_RecordedInstrument, _fragment_Recording, 'query GetRecording($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedInstrument\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))
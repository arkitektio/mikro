from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .coordinate_input import CoordinateInput
from .documents import _fragment_ElementConfig, _fragment_Imaging, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_ReadoutAt, _fragment_SettingAt
from .readout_at import ReadoutAt

class GetRecordingAtQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recording_at: tuple[ReadoutAt, ...] = Field(alias='recordingAt')
    'Every read that made one position, with what was held meanwhile, when it was, and which way the light went. An axis left out is named by what needs it. `at` can also name a loop of the recording that the data does not show'
    model_config = ConfigDict(frozen=True)

class GetRecordingAtQuery(_DeferredModel):
    """ Every read that made one position: when, what was held, and what the light met."""
    array_dataset: GetRecordingAtQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID
        at: list[CoordinateInput]

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece, _fragment_Imaging, _fragment_LightPath, _fragment_SettingAt, _fragment_ReadoutAt, 'query GetRecordingAt($id: ID!, $at: [CoordinateInput!]!) {\n  arrayDataset(id: $id) {\n    id\n    recordingAt(at: $at) {\n      ...ReadoutAt\n      __typename\n    }\n    __typename\n  }\n}'))
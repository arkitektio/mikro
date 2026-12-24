from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .block_input import RecordingBlockInput
from .claim_input import ClaimInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .recorded_with_input import RecordedWithInput
from .table_dataset import TableDataset

class StateTableRecordingInput(_DeferredModel):
    """Input for saying, or correcting, how a table was recorded. What is given replaces what was said before, whole; what is left out stays"""
    recorded_with: RecordedWithInput | None = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: RecordingBlockInput | None = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    table: ID

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, table: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StateTableRecordingMutation(_DeferredModel):
    """ How a table was recorded, a row per event. Each thing given replaces what was said of it before."""
    state_table_recording: TableDataset = Field(alias='stateTableRecording')
    'Say how a table was recorded, or correct it: the events of an event camera, a list of photons. Not on a table computed from other data: its source says it'

    class Arguments(_DeferredModel):
        input: StateTableRecordingInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'mutation StateTableRecording($input: StateTableRecordingInput!) {\n  stateTableRecording(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'))
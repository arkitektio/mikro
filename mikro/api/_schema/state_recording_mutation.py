from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .array_dataset import ArrayDataset
from .base import _DeferredModel, _signature_only
from .block_input import RecordingBlockInput
from .claim_input import ClaimInput
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore
from .recorded_with_input import RecordedWithInput

class StateRecordingInput(_DeferredModel):
    """Input for saying, or correcting, how a dataset was recorded. What is given replaces what was said before, whole; what is left out stays"""
    recorded_with: RecordedWithInput | None = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: RecordingBlockInput | None = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    dataset: ID

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StateRecordingMutation(_DeferredModel):
    """ How a dataset was recorded. Each thing given replaces what was said of it before."""
    state_recording: ArrayDataset = Field(alias='stateRecording')
    'Say how a dataset was recorded, or correct it: with what, what was held, repeated and read, and when. Not on data computed from other data: its source says it'

    class Arguments(_DeferredModel):
        input: StateRecordingInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'mutation StateRecording($input: StateRecordingInput!) {\n  stateRecording(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'))
from collections.abc import Iterable
from datetime import datetime
from mikro.scalars import ArrayCoercible, ArrayLike, AxisName
from mikro.traits import CreateADatasetTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .array_dataset import ArrayDataset
from .axis_input import AxisInput
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .block_input import RecordingBlockInput
from .claim_input import ClaimInput
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore
from .enums import SourceCompression
from .recorded_with_input import RecordedWithInput
from .scale_input import ScaleInput
from .source_file_input import SourceFileInput

class CreateArrayDatasetInput(CreateADatasetTrait, _DeferredModel):
    """Input type for creating a root array dataset: an acquisition or an import. Data computed from other data is created with `createDerivedArrayDataset`. Its axes are structural (name and kind); physical units, if known, arrive afterwards through createCoordinateSystem with a registrations entry naming the dataset"""
    recorded_with: 'RecordedWithInput | None' = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: 'RecordingBlockInput | None' = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    data: ArrayLike
    scales: Annotated[tuple['ScaleInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    name: str
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    source_compression: SourceCompression | None = Field(validation_alias=AliasChoices('source_compression', 'sourceCompression'), serialization_alias='sourceCompression', default=None)

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, data: 'ArrayCoercible', scales: 'Iterable[ScaleInput]'=..., name: 'str', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, source_compression: 'SourceCompression | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateArrayDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_array_dataset: ArrayDataset = Field(alias='createArrayDataset')
    'Create a root dataset -- an acquisition or an import -- from array-like data with optional coordinate anchors and OME metadata. Data computed from other data goes through `createDerivedArrayDataset`'

    class Arguments(_DeferredModel):
        input: CreateArrayDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'mutation CreateArrayDataset($input: CreateArrayDatasetInput!) {\n  createArrayDataset(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'))
from collections.abc import Iterable
from mikro.scalars import AxisPositions
from mikro.traits import AxisAnchorsInputTrait, MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .axis_anchor_input import AxisAnchorInput
from .base import _DeferredModel, _signature_only
from .documents import _fragment_PhasorCalibration

class CreatePhasorCalibrationInput(AxisAnchorsInputTrait, _DeferredModel):
    """Attach an instrument-response correction to a dataset, taking a raw phasor to a calibrated one. Measured once per detector from a reference acquisition. Its absence is legitimate: an uncalibrated phasor still renders, its hue is just not traceable to an absolute lifetime"""
    axis: str = Field(description='The axis the correction applies to')
    harmonic: int | None = Field(default=None, description='The harmonic the correction applies at')
    phase_offset: float | None = Field(validation_alias=AliasChoices('phase_offset', 'phaseOffset'), serialization_alias='phaseOffset', default=None, description='The phase correction in radians')
    modulation_factor: float | None = Field(validation_alias=AliasChoices('modulation_factor', 'modulationFactor'), serialization_alias='modulationFactor', default=None, description='The modulation correction')
    reference: str | None = Field(default=None, description='What the correction was measured against')
    dataset: ID = Field(description='The ID of the dataset the correction applies to')
    axis_anchors: tuple[AxisAnchorInput, ...] | None = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors', default=None, description='The coordinates the correction is pinned to')

    @_signature_only
    def __init__(self, *, axis: 'str', harmonic: 'int | None'=None, phase_offset: 'float | None'=None, modulation_factor: 'float | None'=None, reference: 'str | None'=None, dataset: 'IDCoercible', axis_anchors: 'Iterable[AxisAnchorInput] | None | AxisPositions'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorCalibration(MikroFetchable, _DeferredModel):
    """The instrument-response correction taking a raw phasor to a calibrated one, pinned to a coordinate anchor. An acquisition fact, not a display choice: two layers over one dataset cannot coherently disagree about it. Its absence means the phasor is uncalibrated, which still renders"""
    typename: Literal['PhasorCalibration'] = Field(alias='__typename', default='PhasorCalibration', exclude=True)
    id: ID
    axis: str
    harmonic: int
    phase_offset: float | None = Field(default=None, alias='phaseOffset')
    modulation_factor: float | None = Field(default=None, alias='modulationFactor')
    reference: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_PhasorCalibration
        name = 'PhasorCalibration'
        type = 'PhasorCalibration'

class CreatePhasorCalibrationMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_phasor_calibration: PhasorCalibration = Field(alias='createPhasorCalibration')
    'Attach an instrument-response correction to a dataset, taking a raw phasor to a calibrated one'

    class Arguments(_DeferredModel):
        input: CreatePhasorCalibrationInput

    class Meta:
        document = '\n\n'.join((_fragment_PhasorCalibration, 'mutation CreatePhasorCalibration($input: CreatePhasorCalibrationInput!) {\n  createPhasorCalibration(input: $input) {\n    ...PhasorCalibration\n    __typename\n  }\n}'))
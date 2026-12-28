from collections.abc import Iterable
from kanne.scalars import Unit, UnitCoercible
from mikro.scalars import AxisPositions
from mikro.traits import CoordinateAnchorInputTrait, LabelInputTrait, ValueHistogramInputTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated, Any
from .axis_anchor_input import AxisAnchorInput
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import ColorMap, SegmentationKind, ValueQuantity

class ColumnSummaryInput(_DeferredModel):
    """What a client computed over one column of a table, pinned to an anchor of it so every later reader finds it: a histogram, the distinct values. The server never scans a table's rows; whoever holds an access grant computes this once"""
    column: str = Field(description='The name of the column summarised')
    histogram: Annotated[tuple[float, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='The counts per bin (y values)')
    'The counts per bin (y values)\nDefault: []'
    bins: Annotated[tuple[float, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='The bins (x values): their edges, one more than the counts, or their centres, as many')
    'The bins (x values): their edges, one more than the counts, or their centres, as many\nDefault: []'
    distinct_values: Any | None = Field(validation_alias=AliasChoices('distinct_values', 'distinctValues'), serialization_alias='distinctValues', default=None, description='The distinct values, most frequent first')
    distinct_count: int | None = Field(validation_alias=AliasChoices('distinct_count', 'distinctCount'), serialization_alias='distinctCount', default=None, description='How many distinct values the column holds')

    @_signature_only
    def __init__(self, *, column: 'str', histogram: 'Iterable[float]'=..., bins: 'Iterable[float]'=..., distinct_values: 'Any | None'=None, distinct_count: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateAnchorInput(CoordinateAnchorInputTrait, _DeferredModel):
    """Describes the values at some coordinates: what they are called, what they are of, whether they are a segmentation, how they are distributed. How they came to be is no anchor's: what happened is the dataset's `recording`, what they were computed from its `derivedFrom`"""
    axis_anchors: tuple[AxisAnchorInput, ...] = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors')
    value_histogram: 'ValueHistogramInput | None' = Field(validation_alias=AliasChoices('value_histogram', 'valueHistogram'), serialization_alias='valueHistogram', default=None)
    label: 'LabelInput | None' = None
    meaning: 'ValueMeaningInput | None' = None
    segmentation: 'SegmentationInput | None' = None
    default_display: 'DefaultDisplayInput | None' = Field(validation_alias=AliasChoices('default_display', 'defaultDisplay'), serialization_alias='defaultDisplay', default=None)
    phasor_histogram: 'PhasorHistogramInput | None' = Field(validation_alias=AliasChoices('phasor_histogram', 'phasorHistogram'), serialization_alias='phasorHistogram', default=None)
    phasor_calibration: 'PhasorCalibrationInput | None' = Field(validation_alias=AliasChoices('phasor_calibration', 'phasorCalibration'), serialization_alias='phasorCalibration', default=None)
    column_summaries: tuple[ColumnSummaryInput, ...] | None = Field(validation_alias=AliasChoices('column_summaries', 'columnSummaries'), serialization_alias='columnSummaries', default=None)

    @_signature_only
    def __init__(self, *, axis_anchors: 'Iterable[AxisAnchorInput] | AxisPositions', value_histogram: 'ValueHistogramInput | None'=None, label: 'LabelInput | str | None'=None, meaning: 'ValueMeaningInput | None'=None, segmentation: 'SegmentationInput | None'=None, default_display: 'DefaultDisplayInput | None'=None, phasor_histogram: 'PhasorHistogramInput | None'=None, phasor_calibration: 'PhasorCalibrationInput | None'=None, column_summaries: 'Iterable[ColumnSummaryInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DefaultDisplayInput(_DeferredModel):
    """How the values at an anchor's coordinates are drawn unless a layer says otherwise. Every field is optional; what is left out falls through to the data it was derived from, then to the defaults"""
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    rgb: tuple[int, ...] | None = None
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)

    @_signature_only
    def __init__(self, *, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, rgb: 'Iterable[int] | None'=None, white_balance: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelInput(LabelInputTrait, _DeferredModel):
    """Input type for a label, which specifies a label to associate with a coordinate anchor or an image"""
    label: str
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorCalibrationInput(_DeferredModel):
    """Input type for an instrument-response correction: the phase offset and modulation factor taking a raw phasor to a calibrated one"""
    axis: str = Field(description='The axis the correction applies to')
    harmonic: int | None = Field(default=None, description='The harmonic the correction applies at')
    phase_offset: float | None = Field(validation_alias=AliasChoices('phase_offset', 'phaseOffset'), serialization_alias='phaseOffset', default=None, description='The phase correction in radians')
    modulation_factor: float | None = Field(validation_alias=AliasChoices('modulation_factor', 'modulationFactor'), serialization_alias='modulationFactor', default=None, description='The modulation correction')
    reference: str | None = Field(default=None, description='What the correction was measured against')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorHistogramInput(_DeferredModel):
    """Input type for a phasor distribution: the 2D (g, s) density of a phasor taken over one axis at one harmonic, plus the summed profile it came from. Persisted so a client can pick a value range for a phasor overlay without reading the cube"""
    axis: str = Field(description='The axis the phasor was taken over')
    counts: tuple[float, ...] = Field(description='The flattened bins x bins density')
    harmonic: int | None = Field(default=None, description='The harmonic the phasor was taken at')
    bins: int | None = Field(default=None, description='The resolution of the square (g, s) density grid')
    g_min: float | None = Field(validation_alias=AliasChoices('g_min', 'gMin'), serialization_alias='gMin', default=None)
    g_max: float | None = Field(validation_alias=AliasChoices('g_max', 'gMax'), serialization_alias='gMax', default=None)
    s_min: float | None = Field(validation_alias=AliasChoices('s_min', 'sMin'), serialization_alias='sMin', default=None)
    s_max: float | None = Field(validation_alias=AliasChoices('s_max', 'sMax'), serialization_alias='sMax', default=None)
    total: int | None = None
    calibrated: bool | None = None
    profile: tuple[float, ...] | None = None

    @_signature_only
    def __init__(self, *, axis: 'str', counts: 'Iterable[float]', harmonic: 'int | None'=None, bins: 'int | None'=None, g_min: 'float | None'=None, g_max: 'float | None'=None, s_min: 'float | None'=None, s_max: 'float | None'=None, total: 'int | None'=None, calibrated: 'bool | None'=None, profile: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SegmentationInput(_DeferredModel):
    """The values at the anchor's coordinates are a segmentation of this kind"""
    kind: SegmentationKind
    model_config = ConfigDict(frozen=True, extra='forbid')

class ValueHistogramInput(ValueHistogramInputTrait, _DeferredModel):
    """Input type for a value histogram, which specifies the histogram of pixel values along certain dimensions to provide additional context about the distribution of pixel values in an image"""
    histogram: tuple[float, ...] = Field(description='The histogram of the pixel values (y values)')
    bins: tuple[float, ...] = Field(description='The bin indices of the histogram (x values)')
    min: float | None = Field(default=None, description='The minimum pixel value of the histogram')
    max: float | None = Field(default=None, description='The maximum pixel value of the histogram')
    p1: float | None = Field(default=None, description='The 1st percentile pixel value of the histogram')
    p99: float | None = Field(default=None, description='The 99th percentile pixel value of the histogram')

    @_signature_only
    def __init__(self, *, histogram: 'Iterable[float]', bins: 'Iterable[float]', min: 'float | None'=None, max: 'float | None'=None, p1: 'float | None'=None, p99: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ValueMeaningInput(_DeferredModel):
    """What the values at the anchor's coordinates are of. Left out, they are how much signal there was, in no known unit"""
    quantity: ValueQuantity
    unit: Unit | None = None

    @_signature_only
    def __init__(self, *, quantity: 'ValueQuantity', unit: 'UnitCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
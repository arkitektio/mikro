from collections.abc import Iterable
from mikro.scalars import AxisPositions
from mikro.traits import AxisAnchorsInputTrait, MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .axis_anchor_input import AxisAnchorInput
from .base import _DeferredModel, _signature_only
from .documents import _fragment_PhasorHistogram

class CreatePhasorHistogramInput(AxisAnchorsInputTrait, _DeferredModel):
    """Attach a phasor distribution to a dataset: the 2D (g, s) density of a phasor taken over one axis at one harmonic. Computed after ingest by a task that reads the cube; recomputing at the same harmonic replaces it, while a second harmonic lands beside the first"""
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
    dataset: ID = Field(description='The ID of the dataset the phasor was computed from')
    axis_anchors: tuple[AxisAnchorInput, ...] | None = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors', default=None, description='The coordinates the distribution is pinned to')

    @_signature_only
    def __init__(self, *, axis: 'str', counts: 'Iterable[float]', harmonic: 'int | None'=None, bins: 'int | None'=None, g_min: 'float | None'=None, g_max: 'float | None'=None, s_min: 'float | None'=None, s_max: 'float | None'=None, total: 'int | None'=None, calibrated: 'bool | None'=None, profile: 'Iterable[float] | None'=None, dataset: 'IDCoercible', axis_anchors: 'Iterable[AxisAnchorInput] | None | AxisPositions'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorHistogram(MikroFetchable, _DeferredModel):
    """The distribution of a phasor pinned to a coordinate anchor: a 2D (g, s) density plus the summed profile it was computed from. What ValueHistogram is to an intensity channel -- it lets a client pick a sane value range for a phasor overlay without reading the cube"""
    typename: Literal['PhasorHistogram'] = Field(alias='__typename', default='PhasorHistogram', exclude=True)
    id: ID
    axis: str
    harmonic: int
    bins: int
    g_min: float = Field(alias='gMin')
    g_max: float = Field(alias='gMax')
    s_min: float = Field(alias='sMin')
    s_max: float = Field(alias='sMax')
    total: int | None = Field(default=None)
    calibrated: bool
    counts: tuple[float, ...]
    'The flattened bins x bins (g, s) density, row-major with s outermost'
    profile: tuple[float, ...]
    'The summed profile along the phasor axis (a decay for a MICROTIME axis, a spectrum for a SPECTRUM one), one value per bin'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_PhasorHistogram
        name = 'PhasorHistogram'
        type = 'PhasorHistogram'

class CreatePhasorHistogramMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_phasor_histogram: PhasorHistogram = Field(alias='createPhasorHistogram')
    'Attach a phasor distribution (the 2D g/s density at one axis and harmonic) to a dataset, so a client can range a phasor overlay without reading the cube'

    class Arguments(_DeferredModel):
        input: CreatePhasorHistogramInput

    class Meta:
        document = '\n\n'.join((_fragment_PhasorHistogram, 'mutation CreatePhasorHistogram($input: CreatePhasorHistogramInput!) {\n  createPhasorHistogram(input: $input) {\n    ...PhasorHistogram\n    __typename\n  }\n}'))
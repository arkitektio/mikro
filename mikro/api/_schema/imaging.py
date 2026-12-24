from kanne.scalars import Length
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Imaging
from .enums import DerivedSource

class ImagingMagnification(_DeferredModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingPixelAtSample(_DeferredModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingNumericalAperture(_DeferredModel):
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingResolution(_DeferredModel):
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingScanMagnification(_DeferredModel):
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class Imaging(MikroFetchable, _DeferredModel):
    """What one detector saw, calculated on reading. Every answer there is, the one to trust first; none when nothing says"""
    typename: Literal['Imaging'] = Field(alias='__typename', default='Imaging', exclude=True)
    detector: ID
    "The detector's element id"
    magnification: tuple[ImagingMagnification, ...]
    'From the sample to a camera, adapters and extra zoom included'
    pixel_at_sample: tuple[ImagingPixelAtSample, ...] = Field(alias='pixelAtSample')
    'One pixel, at the sample'
    numerical_aperture: tuple[ImagingNumericalAperture, ...] = Field(alias='numericalAperture')
    "The objective's, or that of the lens used as one"
    resolution: tuple[ImagingResolution, ...]
    'The Rayleigh limit at the middle of the detected band'
    scan_magnification: tuple[ImagingScanMagnification, ...] = Field(alias='scanMagnification')
    "From the intermediate image to a confocal's pinhole"
    contradicts: bool
    'Whether two answers are more than 5 % apart: something stated is wrong or missing'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Imaging
        name = 'Imaging'
        type = 'Imaging'
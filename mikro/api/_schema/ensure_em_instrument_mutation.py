from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .em_hardware_input import EmHardwareInput
from .instrument import Instrument

class EnsureEmInstrumentMutation(_DeferredModel):
    """No documentation found for this operation."""
    ensure_em_instrument: Instrument = Field(alias='ensureEmInstrument')
    'Store an electron microscope in typed parts -- source, lenses, apertures, energy filter, detectors, stage, or CUSTOM -- by its content: the existing one when the same hardware was stored before. Name it from an em state by its `ref`'

    class Arguments(_DeferredModel):
        input: EmHardwareInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation EnsureEmInstrument($input: EmHardwareInput!) {\n  ensureEmInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
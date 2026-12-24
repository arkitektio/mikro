from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .instrument import Instrument
from .mr_hardware_input import MrHardwareInput

class EnsureMrInstrumentMutation(_DeferredModel):
    """No documentation found for this operation."""
    ensure_mr_instrument: Instrument = Field(alias='ensureMrInstrument')
    "Store an MR scanner in typed parts -- magnet, gradients, coils, or CUSTOM -- by its content: the existing one when the same hardware was stored before. Name it from an mr state by its `ref`, and its parts from the pulse train's steps"

    class Arguments(_DeferredModel):
        input: MrHardwareInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation EnsureMrInstrument($input: MrHardwareInput!) {\n  ensureMrInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
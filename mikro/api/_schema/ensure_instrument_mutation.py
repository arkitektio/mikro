from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .instrument import Instrument
from .instrument_input import InstrumentInput

class EnsureInstrumentMutation(_DeferredModel):
    """ Idempotent: the same optics come back as the same instrument, with the same ref."""
    ensure_instrument: Instrument = Field(alias='ensureInstrument')
    "Store an instrument -- a microscope's optics, alternatives included -- by its content: the existing one when the same optics were stored before. Name it from an optikit state by its `ref`"

    class Arguments(_DeferredModel):
        input: InstrumentInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation EnsureInstrument($input: InstrumentInput!) {\n  ensureInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
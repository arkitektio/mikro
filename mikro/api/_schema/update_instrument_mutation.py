from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .instrument import Instrument

class UpdateInstrumentInput(_DeferredModel):
    """Input for naming an instrument. The name is a label: the instrument's ref and optics stay"""
    id: ID
    name: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateInstrumentMutation(_DeferredModel):
    """ A label only: the ref and optics stay."""
    update_instrument: Instrument = Field(alias='updateInstrument')
    "Name an instrument, e.g. 'LSM 980, room 2.14'. The name is a label: its ref and optics stay"

    class Arguments(_DeferredModel):
        input: UpdateInstrumentInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation UpdateInstrument($input: UpdateInstrumentInput!) {\n  updateInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
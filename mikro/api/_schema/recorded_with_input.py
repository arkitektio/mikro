from collections.abc import Iterable
from mikro.scalars import Beam
from mikro.traits import RecordedWithInputTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .instrument_edge_input import InstrumentEdgeInput
from .instrument_element_input import InstrumentElementInput
from .part_identifier_input import PartIdentifierInput

class RecordedWithInput(RecordedWithInputTrait, _DeferredModel):
    """The instrument a dataset was recorded with: one that is stored, by its id, or its parts and what goes between them. Parts that make an instrument there already is name that one, so datasets share it. How it was set is in the `recording`"""
    instrument: ID | None = Field(default=None, description='The id of a stored instrument (`createInstrument`). This or `elements`')
    elements: tuple[InstrumentElementInput, ...] | None = Field(default=None, description='Every part, alternatives included: a turret lists its `slots`. The sample is one of them')
    edges: tuple[InstrumentEdgeInput, ...] | None = Field(default=None, description='What goes between them: light, electrons, X-rays, radio waves, fields and wires. Between a coil and the sample one edge is enough, either way around')
    identifiers: tuple[PartIdentifierInput, ...] | None = Field(default=None, description='Which machine it is as a whole, as far as the file says: its serial, its design')

    @_signature_only
    def __init__(self, *, instrument: 'IDCoercible | None'=None, elements: 'Iterable[InstrumentElementInput] | None'=None, edges: 'Iterable[InstrumentEdgeInput | Beam] | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
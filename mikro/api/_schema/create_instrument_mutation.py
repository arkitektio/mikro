from collections.abc import Iterable
from mikro.scalars import Beam
from pydantic import BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_InstrumentPart, _fragment_NominalBasis, _fragment_PartNominal, _fragment_RecordedInstrument
from .instrument_edge_input import InstrumentEdgeInput
from .instrument_element_input import InstrumentElementInput
from .part_identifier_input import PartIdentifierInput
from .recorded_instrument import RecordedInstrument

class CreateInstrumentInput(_DeferredModel):
    """An instrument, whatever sort of machine it is: its parts, and what goes between them. Datasets name it in `recordedWith`, and share it. It says nothing about how anything was set"""
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    elements: tuple['InstrumentElementInput', ...]
    edges: Annotated[tuple['InstrumentEdgeInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    name: str | None = None

    @_signature_only
    def __init__(self, *, identifiers: 'Iterable[PartIdentifierInput]'=..., elements: 'Iterable[InstrumentElementInput]', edges: 'Iterable[InstrumentEdgeInput | Beam]'=..., name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateInstrumentMutation(_DeferredModel):
    """ One instrument, whatever goes through it, stored once: the same parts and edges come back as the
 same instrument. A dataset is then `recorded_with` its id."""
    create_instrument: RecordedInstrument = Field(alias='createInstrument')
    'Store an instrument by its content -- its parts, and what goes between them, whatever sort of machine it is -- so that datasets can be `recordedWith` it: the existing one when the same was stored before'

    class Arguments(_DeferredModel):
        input: CreateInstrumentInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_PartNominal, _fragment_InstrumentPart, _fragment_RecordedInstrument, 'mutation CreateInstrument($input: CreateInstrumentInput!) {\n  createInstrument(input: $input) {\n    ...RecordedInstrument\n    __typename\n  }\n}'))
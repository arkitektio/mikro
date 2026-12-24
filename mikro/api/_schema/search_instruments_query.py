from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .instrument import Instrument
from .offset_pagination_input import OffsetPaginationInput

class SearchInstrumentsQuery(_DeferredModel):
    """No documentation found for this operation."""
    instruments: tuple[Instrument, ...]
    'List instruments (microscope optics, MR and CT scanners, ephys rigs; each stored once by its content)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'query SearchInstruments($search: String, $pagination: OffsetPaginationInput) {\n  instruments(filters: { search: $search }, pagination: $pagination) {\n    ...Instrument\n    __typename\n  }\n}'))
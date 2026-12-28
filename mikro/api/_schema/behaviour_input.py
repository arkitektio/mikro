from collections.abc import Iterable
from datetime import date
from kanne.scalars import Length, LengthCoercible
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import BarcodeSymbology, BehaviourType

class BarcodedInput(_DeferredModel):
    """How the code on each one's label is drawn"""
    symbology: Annotated[BarcodeSymbology | None, GraphQLDefault('DATA_MATRIX'), BeforeValidator(_not_null)] = Field(default=None, description='DATA_MATRIX (the smallest: tubes) or QR')
    'DATA_MATRIX (the smallest: tubes) or QR\nDefault: DATA_MATRIX'

    @_signature_only
    def __init__(self, *, symbology: 'BarcodeSymbology'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputFluoresces(_DeferredModel):
    """'fluoresces' variant of the @oneOf input 'BehaviourInput'"""
    fluoresces: 'FluorescesInput'
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStains(_DeferredModel):
    """It absorbs light: hematoxylin, eosin, DAB"""
    stains: 'StainsInput' = Field(description='It absorbs light: hematoxylin, eosin, DAB')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBinds(_DeferredModel):
    """A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI"""
    binds: ID = Field(description='A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBears(_DeferredModel):
    """A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in; also the DNA a mouse line, a virus or a plasmid has in it"""
    bears: ID = Field(description="A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in; also the DNA a mouse line, a virus or a plasmid has in it")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputEncodes(_DeferredModel):
    """It is a stretch of DNA or RNA, and this is made from it (say it again for a second product)"""
    encodes: 'EncodesInput' = Field(description='It is a stretch of DNA or RNA, and this is made from it (say it again for a second product)')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputExpires(_DeferredModel):
    """The day every one of its entities expires"""
    expires: date = Field(description='The day every one of its entities expires')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputRelates(_DeferredModel):
    """Every one relates to a kind, by a curated relation type"""
    relates: 'RelatesInput' = Field(description='Every one relates to a kind, by a curated relation type')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStorable(_DeferredModel):
    """Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement"""
    storable: 'StorableInput' = Field(description='Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputOrderable(_DeferredModel):
    """It can be ordered: one vendor's offer (a kind may have several)"""
    orderable: 'OrderableInput' = Field(description="It can be ordered: one vendor's offer (a kind may have several)")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputEach(_DeferredModel):
    """Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own"""
    each: 'EachOwnInput' = Field(description='Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputIdentifiable(_DeferredModel):
    """Each one is a person (a specimen kind, before its first entity): the server names it by this template"""
    identifiable: 'IdentifiableInput' = Field(description='Each one is a person (a specimen kind, before its first entity): the server names it by this template')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBarcoded(_DeferredModel):
    """Each one carries a code on its label: a new one gets its own, unless made with a `reference`"""
    barcoded: BarcodedInput = Field(description='Each one carries a code on its label: a new one gets its own, unless made with a `reference`')
    model_config = ConfigDict(frozen=True, extra='forbid')
BehaviourInput = BehaviourInputFluoresces | BehaviourInputStains | BehaviourInputBinds | BehaviourInputBears | BehaviourInputEncodes | BehaviourInputExpires | BehaviourInputRelates | BehaviourInputStorable | BehaviourInputOrderable | BehaviourInputEach | BehaviourInputIdentifiable | BehaviourInputBarcoded

class CurvePointInput(_DeferredModel):
    """One point of a measured curve"""
    wavelength: Length = Field(description='Where')
    value: float = Field(description='How much, usually 0-1')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible', value: 'float') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EachOwnInput(_DeferredModel):
    """Something each of a kind's entities does differently: the column holding each one's own value; RELATES: each one's relations of a type"""
    type: BehaviourType
    attribute: str | None = Field(default=None, description='The column it marks: PEAKS for FLUORESCES, STAIN for STAINS, KINDS for BINDS and BEARS, DATE for EXPIRES, FLOAT for QUANTIFIED. Omitted: `peaks`, `stain`, `binds`, `bears`, `expires_on` or `amount`, declared if the kind has none. Not for RELATES')
    unit: str | None = Field(default=None, description='QUANTIFIED: what it is counted in (µl, mg, count), when its column has no unit yet')
    relation: ID | None = Field(default=None, description='RELATES: the relation type each of its entities relates by, to entities of their own')

    @_signature_only
    def __init__(self, *, type: 'BehaviourType', attribute: 'str | None'=None, unit: 'str | None'=None, relation: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EncodesInput(_DeferredModel):
    """What is made from a stretch of DNA or RNA, as it was built. Where it is then made is an observation, and not said here"""
    product: ID = Field(description='The kind made from it: GCaMP6f, Cre, a guide RNA; for a fusion protein a kind that BEARS both of its parts')
    promoter: ID | None = Field(default=None, description='The kind of promoter in front of it: hSyn, CAG. Left out: not known, or that of the gene it was put into')
    needs: tuple[ID, ...] | None = Field(default=None, description='The kinds it was built to need, all of them, before anything is made: Cre for a floxed one, tamoxifen')

    @_signature_only
    def __init__(self, *, product: 'IDCoercible', promoter: 'IDCoercible | None'=None, needs: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FluorescesInput(_DeferredModel):
    """Its peaks, and its whole spectrum where that was measured: a channel whose light excites it and lets its glow through detects it"""
    excitation: Length | None = Field(default=None, description="Its excitation peak, e.g. '495 nm'")
    emission: Length = Field(description="Its emission peak, e.g. '519 nm'")
    excitation_curve: tuple[CurvePointInput, ...] | None = Field(validation_alias=AliasChoices('excitation_curve', 'excitationCurve'), serialization_alias='excitationCurve', default=None, description='How well each wavelength excites it, every point that was measured; stored with its best as 1. Left out, the one it has stays; empty, it has none')
    emission_curve: tuple[CurvePointInput, ...] | None = Field(validation_alias=AliasChoices('emission_curve', 'emissionCurve'), serialization_alias='emissionCurve', default=None, description='How much it gives off at each wavelength, likewise')
    state: str | None = Field(default=None, description="The kind's state it does so in, by key. Left out, the one it has at these peaks stays; null, always")

    @_signature_only
    def __init__(self, *, excitation: 'LengthCoercible | None'=None, emission: 'LengthCoercible', excitation_curve: 'Iterable[CurvePointInput] | None'=None, emission_curve: 'Iterable[CurvePointInput] | None'=None, state: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentifiableInput(_DeferredModel):
    """How the server names a person: its pseudonym template"""
    template: str | None = Field(default=None, description='`sub-{n:03}` (a counter that never repeats), `{codename}` (`quiet heron`) or `{reference}` (its code without the scheme: `epigliom:EPI-017` → `EPI-017`), around any text; default `<kind key>-{n:04}`')
    model_config = ConfigDict(frozen=True, extra='forbid')

class OrderableInput(_DeferredModel):
    """A vendor's offer: who sells it, under which number, in which pack"""
    vendor: str = Field(description='Who sells it: Abcam, Thermo Fisher')
    catalog_number: str | None = Field(validation_alias=AliasChoices('catalog_number', 'catalogNumber'), serialization_alias='catalogNumber', default=None, description="The vendor's catalogue number")
    pack_size: str | None = Field(validation_alias=AliasChoices('pack_size', 'packSize'), serialization_alias='packSize', default=None, description='What one order brings: `100 µl`, `5 x 1 mg`')
    url: str | None = Field(default=None, description='Its shop page')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RelatesInput(_DeferredModel):
    """Every one of a kind relates to a kind, by a relation type"""
    relation: ID = Field(description='The relation type')
    target: ID = Field(description='The kind every one relates to: a Purkinje cell projects to the deep cerebellar nuclei')

    @_signature_only
    def __init__(self, *, relation: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StainsInput(_DeferredModel):
    """How it absorbs, at least one of: a transmitted-light channel shows it"""
    absorbance: Length | None = Field(default=None, description="Its absorbance peak, e.g. '540 nm'")
    vector: tuple[float, ...] | None = Field(default=None, description='Its reference RGB optical density for colour deconvolution, e.g. hematoxylin [0.65, 0.70, 0.29]; stored unit length')

    @_signature_only
    def __init__(self, *, absorbance: 'LengthCoercible | None'=None, vector: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StorableInput(_DeferredModel):
    """How every one of a kind is kept: at -20 °C, protected from light. Both may be left out: it is stored, no more said"""
    temperature: float | None = Field(default=None, description='In °C')
    note: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
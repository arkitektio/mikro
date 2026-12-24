from collections.abc import Iterable
from datetime import date
from kanne.scalars import Length, LengthCoercible
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .enums import BarcodeSymbology, BehaviourType

class BarcodedInput(BaseModel):
    """How the code on each one's label is drawn"""
    symbology: Annotated[BarcodeSymbology | None, GraphQLDefault('DATA_MATRIX')] = Field(default=None, description='DATA_MATRIX (the smallest: tubes) or QR')
    'DATA_MATRIX (the smallest: tubes) or QR\nDefault: DATA_MATRIX'
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputFluoresces(BaseModel):
    """'fluoresces' variant of the @oneOf input 'BehaviourInput'"""
    fluoresces: 'FluorescesInput'
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStains(BaseModel):
    """It absorbs light: hematoxylin, eosin, DAB"""
    stains: 'StainsInput' = Field(description='It absorbs light: hematoxylin, eosin, DAB')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBinds(BaseModel):
    """A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI"""
    binds: ID = Field(description='A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBears(BaseModel):
    """A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in"""
    bears: ID = Field(description="A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputExpires(BaseModel):
    """The day every one of its entities expires"""
    expires: date = Field(description='The day every one of its entities expires')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputRelates(BaseModel):
    """Every one relates to a kind, by a curated relation type"""
    relates: 'RelatesInput' = Field(description='Every one relates to a kind, by a curated relation type')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStorable(BaseModel):
    """Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement"""
    storable: 'StorableInput' = Field(description='Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputOrderable(BaseModel):
    """It can be ordered: one vendor's offer (a kind may have several)"""
    orderable: 'OrderableInput' = Field(description="It can be ordered: one vendor's offer (a kind may have several)")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputEach(BaseModel):
    """Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own"""
    each: 'EachOwnInput' = Field(description='Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputIdentifiable(BaseModel):
    """Each one is a person (a specimen kind, before its first entity): the server names it by this template"""
    identifiable: 'IdentifiableInput' = Field(description='Each one is a person (a specimen kind, before its first entity): the server names it by this template')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBarcoded(BaseModel):
    """Each one carries a code on its label: a new one gets its own, unless made with a `reference`"""
    barcoded: BarcodedInput = Field(description='Each one carries a code on its label: a new one gets its own, unless made with a `reference`')
    model_config = ConfigDict(frozen=True, extra='forbid')
BehaviourInput = BehaviourInputFluoresces | BehaviourInputStains | BehaviourInputBinds | BehaviourInputBears | BehaviourInputExpires | BehaviourInputRelates | BehaviourInputStorable | BehaviourInputOrderable | BehaviourInputEach | BehaviourInputIdentifiable | BehaviourInputBarcoded

class EachOwnInput(BaseModel):
    """Something each of a kind's entities does differently: the column holding each one's own value; RELATES: each one's relations of a type"""
    type: BehaviourType
    attribute: str | None = Field(default=None, description='The column it marks: PEAKS for FLUORESCES, STAIN for STAINS, KINDS for BINDS and BEARS, DATE for EXPIRES, FLOAT for QUANTIFIED. Omitted: `peaks`, `stain`, `binds`, `bears`, `expires_on` or `amount`, declared if the kind has none. Not for RELATES')
    unit: str | None = Field(default=None, description='QUANTIFIED: what it is counted in (µl, mg, count), when its column has no unit yet')
    relation: ID | None = Field(default=None, description='RELATES: the relation type each of its entities relates by, to entities of their own')

    @_signature_only
    def __init__(self, *, type: 'BehaviourType', attribute: 'str | None'=None, unit: 'str | None'=None, relation: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FluorescesInput(BaseModel):
    """Its peaks: a channel whose wavelengths agree detects it"""
    excitation: Length | None = Field(default=None, description="Its excitation peak, e.g. '495 nm'")
    emission: Length = Field(description="Its emission peak, e.g. '519 nm'")

    @_signature_only
    def __init__(self, *, excitation: 'LengthCoercible | None'=None, emission: 'LengthCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentifiableInput(BaseModel):
    """How the server names a person: its pseudonym template"""
    template: str | None = Field(default=None, description='`sub-{n:03}` (a counter that never repeats), `{codename}` (`quiet heron`) or `{reference}` (its code without the scheme: `epigliom:EPI-017` → `EPI-017`), around any text; default `<kind key>-{n:04}`')
    model_config = ConfigDict(frozen=True, extra='forbid')

class OrderableInput(BaseModel):
    """A vendor's offer: who sells it, under which number, in which pack"""
    vendor: str = Field(description='Who sells it: Abcam, Thermo Fisher')
    catalog_number: str | None = Field(validation_alias=AliasChoices('catalog_number', 'catalogNumber'), serialization_alias='catalogNumber', default=None, description="The vendor's catalogue number")
    pack_size: str | None = Field(validation_alias=AliasChoices('pack_size', 'packSize'), serialization_alias='packSize', default=None, description='What one order brings: `100 µl`, `5 x 1 mg`')
    url: str | None = Field(default=None, description='Its shop page')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RelatesInput(BaseModel):
    """Every one of a kind relates to a kind, by a relation type"""
    relation: ID = Field(description='The relation type')
    target: ID = Field(description='The kind every one relates to: a Purkinje cell projects to the deep cerebellar nuclei')

    @_signature_only
    def __init__(self, *, relation: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StainsInput(BaseModel):
    """How it absorbs, at least one of: a transmitted-light channel shows it"""
    absorbance: Length | None = Field(default=None, description="Its absorbance peak, e.g. '540 nm'")
    vector: tuple[float, ...] | None = Field(default=None, description='Its reference RGB optical density for colour deconvolution, e.g. hematoxylin [0.65, 0.70, 0.29]; stored unit length')

    @_signature_only
    def __init__(self, *, absorbance: 'LengthCoercible | None'=None, vector: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StorableInput(BaseModel):
    """How every one of a kind is kept: at -20 °C, protected from light. Both may be left out: it is stored, no more said"""
    temperature: float | None = Field(default=None, description='In °C')
    note: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
BehaviourInputEach.model_rebuild()
BehaviourInputFluoresces.model_rebuild()
BehaviourInputIdentifiable.model_rebuild()
BehaviourInputOrderable.model_rebuild()
BehaviourInputRelates.model_rebuild()
BehaviourInputStains.model_rebuild()
BehaviourInputStorable.model_rebuild()
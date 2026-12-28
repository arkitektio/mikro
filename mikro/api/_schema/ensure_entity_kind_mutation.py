from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .behaviour_input import BehaviourInput
from .documents import _fragment_EntityKind, _fragment_Parameter
from .entity_kind import EntityKind
from .enums import KindCategory
from .kind_identifier_input import KindIdentifierInput
from .kind_state_input import KindStateInput
from .parameter_input import ParameterInput

class EnsureEntityKindInput(_DeferredModel):
    """A kind, made on first ask"""
    key: str = Field(description='One word, unique per organization: `Cell`, `PyramidalCell`, `MAP2`')
    label: str | None = None
    short_label: str | None = Field(validation_alias=AliasChoices('short_label', 'shortLabel'), serialization_alias='shortLabel', default=None, description='What it is called where there is no room (`αNeuN`), at most 64 characters; set if it has none yet')
    description: str | None = None
    category: KindCategory = Field(description='What its entities are; an existing kind of another is refused')
    behaviours: tuple[BehaviourInput, ...] | None = Field(default=None, description='What it does (fluoresces, stains, binds, bears, expires, carries); added to what it does')
    smiles: str | None = Field(default=None, description="Its structure as SMILES, for a small molecule: DAPI is 'C1=CC(=CC=C1C2=CC3=C(N2)C=C(C=C3)C(=N)N)C(=N)N'")
    identifiers: tuple['KindIdentifierInput', ...] | None = Field(default=None, description='Its entries in public databases (PubChem, UniProt, FPbase, Antibody Registry); added to what it has')
    attributes: tuple['ParameterInput', ...] | None = Field(default=None, description='What its entities record (genotype, sex); set if it declares none yet')
    tags: tuple[str, ...] | None = Field(default=None, description='Words it is filed under (`antibody`); added to what it has')
    states: tuple['KindStateInput', ...] | None = Field(default=None, description='The states its molecules can be in; added to what it has. Not of a specimen')

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, short_label: 'str | None'=None, description: 'str | None'=None, category: 'KindCategory', behaviours: 'Iterable[BehaviourInput] | None'=None, smiles: 'str | None'=None, identifiers: 'Iterable[KindIdentifierInput] | None'=None, attributes: 'Iterable[ParameterInput] | None'=None, tags: 'Iterable[str] | None'=None, states: 'Iterable[KindStateInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnsureEntityKindMutation(_DeferredModel):
    """ Get-or-create by key."""
    ensure_entity_kind: EntityKind = Field(alias='ensureEntityKind')
    'The kind of this key, made on first ask'

    class Arguments(_DeferredModel):
        input: EnsureEntityKindInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, 'mutation EnsureEntityKind($input: EnsureEntityKindInput!) {\n  ensureEntityKind(input: $input) {\n    ...EntityKind\n    __typename\n  }\n}'))
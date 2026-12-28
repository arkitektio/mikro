from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .behaviour_input import BehaviourInput
from .documents import _fragment_EntityKind, _fragment_Parameter
from .entity_kind import EntityKind
from .enums import KindCategory
from .kind_identifier_input import KindIdentifierInput
from .kind_state_input import KindStateInput
from .parameter_input import ParameterInput

class UpdateEntityKindInput(_DeferredModel):
    """Relabel, redescribe or recategorize a kind. Its key is fixed"""
    id: ID
    label: str | None = None
    short_label: str | None = Field(validation_alias=AliasChoices('short_label', 'shortLabel'), serialization_alias='shortLabel', default=None, description='What it is called where there is no room (`αNeuN`), at most 64 characters; null clears')
    description: str | None = None
    category: KindCategory | None = None
    behaviours: tuple[BehaviourInput, ...] | None = Field(default=None, description='What it does, for every one or each its own (then marking a column); replaces the list, null clears. A fluorophore channels or reagents rely on keeps fluorescing. Taking away one that is each its own leaves its column and values')
    smiles: str | None = Field(default=None, description="Its structure as SMILES, for a small molecule: DAPI is 'C1=CC(=CC=C1C2=CC3=C(N2)C=C(C=C3)C(=N)N)C(=N)N'; null clears")
    identifiers: tuple[KindIdentifierInput, ...] | None = Field(default=None, description='Its entries in public databases (PubChem, UniProt, FPbase, Antibody Registry); replaces the list, null clears')
    attributes: tuple[ParameterInput, ...] | None = Field(default=None, description="What its entities record; replaces the list. A column left out is archived, its values kept; one declared again is restored. A held value keeps its key's type, unit and choice")
    tags: tuple[str, ...] | None = Field(default=None, description='Words it is filed under (`antibody`, `virus`); replaces the list')
    states: tuple[KindStateInput, ...] | None = Field(default=None, description='The states its molecules can be in; replaces the list. One a behaviour holds in stays')
    symbol: str | None = Field(default=None, description='What it is drawn as: a LOGO blok in BSX (`<Blok kind="agent" context="logo">`); null clears')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', label: 'str | None'=None, short_label: 'str | None'=None, description: 'str | None'=None, category: 'KindCategory | None'=None, behaviours: 'Iterable[BehaviourInput] | None'=None, smiles: 'str | None'=None, identifiers: 'Iterable[KindIdentifierInput] | None'=None, attributes: 'Iterable[ParameterInput] | None'=None, tags: 'Iterable[str] | None'=None, states: 'Iterable[KindStateInput] | None'=None, symbol: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEntityKindMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_entity_kind: EntityKind = Field(alias='updateEntityKind')
    'Relabel, redescribe or recategorize a kind'

    class Arguments(_DeferredModel):
        input: UpdateEntityKindInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, 'mutation UpdateEntityKind($input: UpdateEntityKindInput!) {\n  updateEntityKind(input: $input) {\n    ...EntityKind\n    __typename\n  }\n}'))
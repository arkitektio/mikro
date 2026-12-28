from kanne.scalars import Length
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_EntityKind, _fragment_Parameter
from .enums import BehaviourType, KindCategory, KindSource
from .parameter import Parameter

class EntityKindBinds(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBears(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindSymbol(_DeferredModel):
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    model_config = ConfigDict(frozen=True)

class EntityKindIdentifiers(_DeferredModel):
    """A kind's entry in a public database"""
    typename: Literal['KindIdentifier'] = Field(alias='__typename', default='KindIdentifier', exclude=True)
    source: KindSource
    accession: str
    'The entry: a PubChem CID, a UniProt accession, an FPbase slug, an RRID number'
    url: str
    "The entry's page"
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursTarget(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursPromoter(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursNeeds(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursOffer(_DeferredModel):
    """A vendor's offer: who sells it, under which number, in which pack"""
    typename: Literal['Offer'] = Field(alias='__typename', default='Offer', exclude=True)
    vendor: str
    catalog_number: str | None = Field(default=None, alias='catalogNumber')
    "The vendor's catalogue number"
    pack_size: str | None = Field(default=None, alias='packSize')
    'What one order brings: `100 µl`, `5 x 1 mg`'
    url: str | None = Field(default=None)
    'Its shop page'
    model_config = ConfigDict(frozen=True)

class EntityKindBehaviours(_DeferredModel):
    typename: Literal['KindBehaviour'] = Field(alias='__typename', default='KindBehaviour', exclude=True)
    id: ID
    type: BehaviourType
    target: EntityKindBehavioursTarget | None = Field(default=None)
    'BINDS, BEARS, ENCODES: the kind it binds, bears or encodes'
    promoter: EntityKindBehavioursPromoter | None = Field(default=None)
    'ENCODES: the promoter built in front of it; null, not known or that of the gene it was put into'
    needs: tuple[EntityKindBehavioursNeeds, ...]
    'ENCODES: the kinds it was built to need, all of them, before anything is made (Cre, tamoxifen)'
    excitation: Length | None = Field(default=None)
    'FLUORESCES: its excitation peak'
    emission: Length | None = Field(default=None)
    'FLUORESCES: its emission peak'
    absorbance: Length | None = Field(default=None)
    'STAINS: its absorbance peak'
    stain_vector: tuple[float, ...] | None = Field(default=None, alias='stainVector')
    'STAINS: its reference RGB optical density, unit length'
    offer: EntityKindBehavioursOffer | None = Field(default=None)
    "ORDERABLE: the vendor's offer"
    model_config = ConfigDict(frozen=True)

class EntityKind(MikroFetchable, _DeferredModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    key: str
    label: str
    short_label: str = Field(alias='shortLabel')
    'What it is called where there is no room (`αNeuN`, `AF488`), as someone typed it; its label where no one did'
    description: str | None = Field(default=None)
    category: KindCategory
    measurable: bool
    "Whether data may MEASURE its entities: a SPECIMEN. Others are MARKED in their specimen's data"
    binds: tuple[EntityKindBinds, ...]
    "What it binds by affinity (its BINDS behaviours): an antigen, a species' IgG, DNA"
    bears: tuple[EntityKindBears, ...]
    "What it bears covalently (its BEARS behaviours): a conjugate's dye, an antibody's IgG"
    smiles: str | None = Field(default=None)
    'Its structure as SMILES, for a small molecule; formula and weight follow from it'
    symbol: EntityKindSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    identifiers: tuple[EntityKindIdentifiers, ...]
    'Its entries in public databases: PubChem, UniProt, FPbase, Antibody Registry'
    fluoresces: bool
    'Whether it fluoresces: a channel can detect it'
    stains: bool
    'Whether it stains: a transmitted-light channel shows it'
    behaviours: tuple[EntityKindBehaviours, ...]
    'What it does: fluoresces, stains, binds a kind, bears a kind (channel labelling walks these); expires, carries (fields of its entities)'
    attributes: tuple[Parameter, ...]
    'What its entities record: genotype, sex'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind))
        name = 'EntityKind'
        type = 'EntityKind'
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_KindFeature, _fragment_KindShape
from .enums import BehaviourType, DescriptorOperator, FeatureCardinality, KindCategory, RuleMode

class KindFeatureLinkablesRequires(_DeferredModel):
    """One constraint a linkable's descriptors meet, as a rekuest port states its `requires`"""
    typename: Literal['FeatureRequirement'] = Field(alias='__typename', default='FeatureRequirement', exclude=True)
    key: str
    operator: DescriptorOperator
    value: Any | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class KindFeatureLinkables(_DeferredModel):
    """What may be a feature: a structure (`@mikro/annotation`), and what its descriptors must say"""
    typename: Literal['FeatureLinkable'] = Field(alias='__typename', default='FeatureLinkable', exclude=True)
    identifier: str
    requires: tuple[KindFeatureLinkablesRequires, ...]
    model_config = ConfigDict(frozen=True)

class KindFeatureSymbol(_DeferredModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditionsProtocol(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditionsAppliedKinds(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditions(_DeferredModel):
    """One condition: the thing underwent the protocol (any version), or is part of one that did, in an event applying one of the kinds"""
    typename: Literal['FeatureCondition'] = Field(alias='__typename', default='FeatureCondition', exclude=True)
    protocol: KindFeatureWhenConditionsProtocol | None = Field(default=None)
    'The protocol; null, any procedure'
    applied_kinds: tuple[KindFeatureWhenConditionsAppliedKinds, ...] = Field(alias='appliedKinds')
    'Reagent kinds the event applied, any of them; empty, any'
    model_config = ConfigDict(frozen=True)

class KindFeatureWhen(_DeferredModel):
    """When a feature is offered: its conditions, OR'd"""
    typename: Literal['FeatureWhen'] = Field(alias='__typename', default='FeatureWhen', exclude=True)
    mode: RuleMode
    'SUGGESTION: offered first where it holds. RULE: only there, and refused elsewhere'
    conditions: tuple[KindFeatureWhenConditions, ...]
    model_config = ConfigDict(frozen=True)

class KindFeature(MikroFetchable, _DeferredModel):
    """A named part of a kind a link points at: `general` (the whole thing), `soma`, `ais.start`"""
    typename: Literal['KindFeature'] = Field(alias='__typename', default='KindFeature', exclude=True)
    key: str
    'Dotted under its parent: `ais.start`'
    label: str | None = Field(default=None)
    description: str | None = Field(default=None)
    'What it is, for whoever links something to it: its definition'
    cardinality: FeatureCardinality
    "How many places may be one entity's feature"
    linkables: tuple[KindFeatureLinkables, ...]
    'What may be it; empty takes anything. Data about the feature needs none of these'
    symbol: KindFeatureSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name'
    when: KindFeatureWhen | None = Field(default=None)
    'Where it is offered: its conditions, as a suggestion or a rule; null, everywhere'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KindFeature
        name = 'KindFeature'
        type = 'KindFeature'

class KindShapeSymbol(_DeferredModel):
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class KindShapeMeasures(_DeferredModel):
    typename: Literal['ReadoutMeasure'] = Field(alias='__typename', default='ReadoutMeasure', exclude=True)
    key: str
    feature: str
    model_config = ConfigDict(frozen=True)

class KindShapeBehaviours(_DeferredModel):
    """One thing a kind does: FLUORESCES (its peaks), STAINS (its absorbance, stain vector), BINDS, BEARS or ENCODES a `target` kind, EXPIRES (on a day), STORABLE (how kept), ORDERABLE (an `offer`); the same for every one of its entities, or different for each, when `attribute` names the column holding each one's own"""
    typename: Literal['KindBehaviour'] = Field(alias='__typename', default='KindBehaviour', exclude=True)
    id: ID
    type: BehaviourType
    model_config = ConfigDict(frozen=True)

class KindShapeContains(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class KindShape(MikroFetchable, _DeferredModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    category: KindCategory
    symbol: KindShapeSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    features: tuple[KindFeature, ...]
    'Its features, `general` (the whole thing) first: the parts a link names, `soma`, `ais.start`'
    measures: tuple[KindShapeMeasures, ...]
    "Its default measures: what a project's readout of it starts from"
    behaviours: tuple[KindShapeBehaviours, ...]
    'What it does: fluoresces, stains, binds a kind, bears a kind (channel labelling walks these); expires, carries (fields of its entities)'
    contains: tuple[KindShapeContains, ...]
    'The structure kinds its things may hold, as declared (walked through them when offering features)'
    contains_mode: RuleMode = Field(alias='containsMode')
    'SUGGESTION: what it contains is offered first. RULE: nothing else may be part of its things'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_KindFeature, _fragment_KindShape))
        name = 'KindShape'
        type = 'EntityKind'
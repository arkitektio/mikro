from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_KindFeature, _fragment_KindShape
from .enums import FeatureCardinality, RuleMode
from .kind_shape import KindShape
from .readout_measure_input import ReadoutMeasureInput

class FeatureConditionInput(_DeferredModel):
    """One condition: the thing underwent the protocol (any version), or is part of one that did, in an event applying one of the kinds"""
    protocol: ID | None = Field(default=None, description='The protocol; left out, any procedure')
    applied_kinds: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('applied_kinds', 'appliedKinds'), serialization_alias='appliedKinds', default=None, description='Reagent kinds the event applied, any of them (anti-AnkG, anti-βIV-spectrin); left out, any')

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, applied_kinds: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FeatureLinkableInput(_DeferredModel):
    """What may be a feature: a structure identifier and, for one of mikro's own, what its descriptors must say"""
    identifier: str = Field(description="`@mikro/annotation`, `@mikro/masklabel`, `@mikro/arraydataset`, or another service's (`@elektro/trace`)")
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description="What its descriptors must say, as a port's `requires`: `@mikro/annotation_kind` IN [POINT]. Only mikro's own structures take any")

    @_signature_only
    def __init__(self, *, identifier: 'str', requires: 'Iterable[DescriptorConstraintInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FeatureWhenInput(_DeferredModel):
    """When a feature is offered: its conditions, OR'd, as a suggestion or a rule"""
    conditions: tuple[FeatureConditionInput, ...]
    mode: Annotated[RuleMode | None, GraphQLDefault('SUGGESTION'), BeforeValidator(_not_null)] = Field(default=None, description='SUGGESTION: offered first where it holds. RULE: offered only there, and marking it elsewhere is refused')
    'SUGGESTION: offered first where it holds. RULE: offered only there, and marking it elsewhere is refused\nDefault: SUGGESTION'

    @_signature_only
    def __init__(self, *, conditions: 'Iterable[FeatureConditionInput]', mode: 'RuleMode'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class KindFeatureInput(_DeferredModel):
    """One feature a kind declares"""
    key: str = Field(description='A lowercase word, or dotted under a feature declared before it: `soma`, `ais.start`. `general` narrows the whole thing')
    label: str | None = None
    description: str | None = Field(default=None, description='What it is, shown to whoever links something to it: its definition')
    cardinality: Annotated[FeatureCardinality | None, GraphQLDefault('MANY'), BeforeValidator(_not_null)] = Field(default=None, description='ONE: at most one place is it per entity')
    'ONE: at most one place is it per entity\nDefault: MANY'
    linkables: tuple[FeatureLinkableInput, ...] | None = Field(default=None, description='What may be it; none takes anything')
    symbol: str | None = Field(default=None, description='What it is drawn as: a logo blok in BSX (`<Blok context="logo">`), as a kind\'s symbol. Left out, it has none')
    when: FeatureWhenInput | None = Field(default=None, description='Where it is offered (the AIS: on things immunostained for AnkG); left out, everywhere')

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, description: 'str | None'=None, cardinality: 'FeatureCardinality'=..., linkables: 'Iterable[FeatureLinkableInput] | None'=None, symbol: 'str | None'=None, when: 'FeatureWhenInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetKindFeaturesInput(_DeferredModel):
    """Declare a kind's features, replacing the list. A feature links name stays; the links it holds keep fitting it"""
    kind: ID
    features: tuple[KindFeatureInput, ...]
    measures: tuple[ReadoutMeasureInput, ...] | None = Field(default=None, description="Its default measures, replacing the list: what a project's readout of it starts from. Left out, they stay (and must still read declared features)")

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', features: 'Iterable[KindFeatureInput]', measures: 'Iterable[ReadoutMeasureInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetKindFeaturesMutation(_DeferredModel):
    """No documentation found for this operation."""
    set_kind_features: KindShape = Field(alias='setKindFeatures')
    "Declare a kind's features (curators): the parts links name, what may be each, and how many"

    class Arguments(_DeferredModel):
        input: SetKindFeaturesInput

    class Meta:
        document = '\n\n'.join((_fragment_KindFeature, _fragment_KindShape, 'mutation SetKindFeatures($input: SetKindFeaturesInput!) {\n  setKindFeatures(input: $input) {\n    ...KindShape\n    __typename\n  }\n}'))
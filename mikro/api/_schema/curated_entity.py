from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_CuratedEntity

class CuratedEntityKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityPartOfKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityPartOf(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: CuratedEntityPartOfKind
    model_config = ConfigDict(frozen=True)

class CuratedEntityProjects(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsType(_DeferredModel):
    """A curated way one entity relates to another: `Synapses onto` (read back `Receives synapses from`), `Littermate of` (the same both ways). Kinds take it up as a RELATES behaviour"""
    typename: Literal['RelationType'] = Field(alias='__typename', default='RelationType', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsSource(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsTarget(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelations(_DeferredModel):
    """One entity related to another by a relation type, at a feature of each if named. Hidden (kept) while its source's kind no longer relates that way"""
    typename: Literal['Relation'] = Field(alias='__typename', default='Relation', exclude=True)
    id: ID
    type: CuratedEntityRelationsType
    source: CuratedEntityRelationsSource
    target: CuratedEntityRelationsTarget
    source_feature: str | None = Field(default=None, alias='sourceFeature')
    "The source's feature it starts at; null, the whole thing"
    target_feature: str | None = Field(default=None, alias='targetFeature')
    "The target's feature it ends at; null, the whole thing"
    model_config = ConfigDict(frozen=True)

class CuratedEntityHistory(_DeferredModel):
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntity(MikroFetchable, _DeferredModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: CuratedEntityKind
    part_of: CuratedEntityPartOf | None = Field(default=None, alias='partOf')
    'The one thing this is part of'
    projects: tuple[CuratedEntityProjects, ...]
    'The projects it was added to (not those it is in through what it is part of)'
    relations: tuple[CuratedEntityRelations, ...]
    'Its relations, either end: those from it read by their label, those to it by their inverse. Archived ones are left out'
    history: tuple[CuratedEntityHistory, ...]
    'Its participations in procedures and occurrences, in time order; `inherited` adds those of what it is part of'
    attributes: Any
    'Its values of what its kind declares; those you are blind to left out'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_CuratedEntity
        name = 'CuratedEntity'
        type = 'Entity'
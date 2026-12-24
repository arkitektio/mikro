from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity_kind import EntityKind

class EntityPartOf(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class EntitySample(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class EntitySubject(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class Entity(MikroFetchable, _DeferredModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    reference: str | None = Field(default=None)
    'Withheld while blind'
    kind: EntityKind
    part_of: EntityPartOf | None = Field(default=None, alias='partOf')
    'The one thing this is part of'
    sample: EntitySample | None = Field(default=None)
    'The nearest thing it is part of that is a SPECIMEN: the slice a cell lies in; null when none'
    subject: EntitySubject | None = Field(default=None)
    'The outermost thing it is part of: the animal a slice was cut from; null when none'
    attributes: Any
    'Its values of what its kind declares; those you are blind to left out'
    withheld_attributes: tuple[str, ...] = Field(alias='withheldAttributes')
    'The attributes you are blind to: kept from you by a project it is in'
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity))
        name = 'Entity'
        type = 'Entity'
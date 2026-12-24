from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class UpdateEntityInput(_DeferredModel):
    """Rename an entity, set its frame or attributes (its expiry, what it bears of its own: the columns its kind marks). What it is part of is said once, with `setPartOf`"""
    id: ID
    name: str | None = None
    frame: ID | None = None
    attributes: Any | None = Field(default=None, description='Values to set, merged into what it has; a null removes one')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, frame: 'IDCoercible | None'=None, attributes: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEntityMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_entity: Entity = Field(alias='updateEntity')
    'Rename or redescribe an entity, or set its frame'

    class Arguments(_DeferredModel):
        input: UpdateEntityInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'mutation UpdateEntity($input: UpdateEntityInput!) {\n  updateEntity(input: $input) {\n    ...Entity\n    __typename\n  }\n}'))
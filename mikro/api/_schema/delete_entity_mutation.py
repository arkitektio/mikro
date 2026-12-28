from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteEntityInput(_DeferredModel):
    """Trash by id; `cascade` takes its parts, mentions, participations and relations into the same trash"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEntityMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_entity: ID = Field(alias='deleteEntity')
    'Trash a thing; refused while it has parts, mentions, participations or relations unless `cascade`, which takes them along (see `preflightDeleteEntity`). Restorable until purged'

    class Arguments(_DeferredModel):
        input: DeleteEntityInput

    class Meta:
        document = 'mutation DeleteEntity($input: DeleteEntityInput!) {\n  deleteEntity(input: $input)\n}'
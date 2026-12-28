from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteEntityKindInput(_DeferredModel):
    """Trash a kind; `cascade` takes its things (with their parts) and the class mentions of it into the same trash"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEntityKindMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_entity_kind: ID = Field(alias='deleteEntityKind')
    'Trash a kind; refused while anything is of it or labelled as it unless `cascade`, which takes those along (see `preflightDeleteEntityKind`). Restorable until purged'

    class Arguments(_DeferredModel):
        input: DeleteEntityKindInput

    class Meta:
        document = 'mutation DeleteEntityKind($input: DeleteEntityKindInput!) {\n  deleteEntityKind(input: $input)\n}'
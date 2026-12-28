from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .delete_preflight import DeletePreflight
from .documents import _fragment_DeletePreflight
from .enums import LineageNodeKind

class PreflightDeleteDerivedQuery(_DeferredModel):
    """No documentation found for this operation."""
    preflight_delete_derived: DeletePreflight = Field(alias='preflightDeleteDerived')
    'What `deleteDerived` would delete: everything made from this object, transitively, nearest first, with what would stop it and what else cascades. The object itself stays, so it is neither listed nor checked; `needsCascade` says whether anything was made from it at all'

    class Arguments(_DeferredModel):
        kind: LineageNodeKind
        id: ID
        own_only: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('own_only', 'ownOnly'), serialization_alias='ownOnly', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_DeletePreflight, 'query PreflightDeleteDerived($kind: LineageNodeKind!, $id: ID!, $ownOnly: Boolean! = false) {\n  preflightDeleteDerived(kind: $kind, id: $id, ownOnly: $ownOnly) {\n    ...DeletePreflight\n    __typename\n  }\n}'))
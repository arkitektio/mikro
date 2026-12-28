from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .enums import LineageNodeKind

class DeleteDerivedMutation(_DeferredModel):
    """ Everything made from one object, transitively; the object stays. `ownOnly` keeps it to what the calling app made."""
    delete_derived: tuple[ID, ...] = Field(alias='deleteDerived')
    'Delete everything made from one object -- derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset, transitively -- and keep the object. Every row is held to its own owner and delete guards before anything goes; one refusal deletes nothing. Answers the `<kind>:<id>` keys deleted; nothing made from it deletes nothing (`preflightDeleteDerived` lists what it takes)'

    class Arguments(_DeferredModel):
        kind: LineageNodeKind
        id: ID
        own_only: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('own_only', 'ownOnly'), serialization_alias='ownOnly', default=None)

    class Meta:
        document = 'mutation DeleteDerived($kind: LineageNodeKind!, $id: ID!, $ownOnly: Boolean! = false) {\n  deleteDerived(input: { kind: $kind, id: $id, ownOnly: $ownOnly })\n}'
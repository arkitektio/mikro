from collections.abc import Iterable
from mikro.scalars import DerivationKey
from pydantic import BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import LineageNodeKind, Origin

class LineageStepInput(_DeferredModel):
    """One step of a path down the lineage: what a node further down must be. Every field set must hold; none set matches anything"""
    app: str | None = Field(default=None, description="Made with this app (its identifier, e.g. 'openuc'): the app `lineage` names on a node, from its creation's provenance record")
    action: str | None = Field(default=None, description='Made under a task running this action, by its hash: what `lineage` names on the edge into it (`action.hash`). A node made without a task, or under a token from before rekuest named actions, never matches')
    kinds: tuple[LineageNodeKind, ...] | None = Field(default=None, description='Of one of these kinds')
    key: DerivationKey | None = Field(default=None, description='Created with this key: what its app called the output (`mask`). Roots carry `root`')
    origin: Origin | None = Field(default=None, description="Made from the step before it by a function (COMPUTED) or a person (JUDGED); a file's conversion is neither. A path asking for JUDGED anywhere also reaches the shapes judged on data, by their collection")
    direct: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='The very next hop below the node the previous step matched (the root, for the first) rather than any number of hops below it, past nodes that match nothing')
    'The very next hop below the node the previous step matched (the root, for the first) rather than any number of hops below it, past nodes that match nothing\nDefault: False'

    @_signature_only
    def __init__(self, *, app: 'str | None'=None, action: 'str | None'=None, kinds: 'Iterable[LineageNodeKind] | None'=None, key: 'DerivationKey | None'=None, origin: 'Origin | None'=None, direct: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
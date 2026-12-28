from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .amount_input import AmountInput
from .base import _DeferredModel, _signature_only

class ParticipantInput(_DeferredModel):
    """An entity in a role: an existing one (`entity`), for an OUT role a new one (`kind` or `kindKey`, `name`), or for a role with `allowUnknown` only the `kind` of one no one knows"""
    role: str
    id: ID | None = Field(default=None, description='(editing an event) The participant this is: it keeps its place and history while its `entity` is filled in or taken back to a `kind`. Left out, the one of the same role and entity or kind')
    amount: AmountInput | None = Field(default=None, description='(a QUANTIFIED kind) how much it used, in any unit of its dimension: 20 µl of a 1 ml stock')
    entity: ID | None = None
    parameters: Any | None = None
    kind: ID | None = Field(default=None, description="(OUT) a new entity's kind (its id); (IN, THROUGH, `allowUnknown`) what the unknown one was")
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description="(OUT) a new entity's kind by key, made on first ask of the role's one category: for apps; else `kind`")
    name: str | None = None
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None)
    reference: str | None = None
    key: str | None = Field(default=None, description="What `madeFrom` of the other participants names it by; unset, its entity's id. Give one to a new (OUT) participant to name it")
    made_from: tuple[str, ...] | None = Field(validation_alias=AliasChoices('made_from', 'madeFrom'), serialization_alias='madeFrom', default=None, description='(OUT, THROUGH) the participants of this event it was made from, by key, instead of what its role says: the slices of two brains cut at once, the pups of an occurrence')

    @_signature_only
    def __init__(self, *, role: 'str', id: 'IDCoercible | None'=None, amount: 'AmountInput | None'=None, entity: 'IDCoercible | None'=None, parameters: 'Any | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, name: 'str | None'=None, part_of: 'IDCoercible | None'=None, reference: 'str | None'=None, key: 'str | None'=None, made_from: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
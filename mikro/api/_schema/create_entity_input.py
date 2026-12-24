from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .base import _DeferredModel, _signature_only
from .enums import KindCategory

class CreateEntityInput(_DeferredModel):
    """An entity; with a `reference`, the one already holding it is returned"""
    name: str | None = Field(default=None, description="Its name; none: the kind's next (`Sample 13`). An IDENTIFIABLE kind's are the server's pseudonyms, never given")
    kind: ID | None = Field(default=None, description='Its kind, by id')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Its kind, by key (a new one made as `kindCategory`)')
    kind_category: KindCategory | None = Field(validation_alias=AliasChoices('kind_category', 'kindCategory'), serialization_alias='kindCategory', default=None, description='What a kind new by `kindKey` is made as')
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='The one thing it is part of')
    frame: ID | None = Field(default=None, description='Its own coordinate system, if it has one')
    reference: str | None = Field(default=None, description="Get-or-create identity: a URI (`mgi:animal/4411`) is global per organization, a plain key your app's. None, of a BARCODED kind: a code of its own")
    attributes: Any | None = Field(default=None, description="Its values of what its kind declares: `{genotype: 'KO'}`")

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, kind_category: 'KindCategory | None'=None, part_of: 'IDCoercible | None'=None, frame: 'IDCoercible | None'=None, reference: 'str | None'=None, attributes: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
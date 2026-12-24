from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .enums import ClassVerb

class ClassMentionFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    and_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    verb: ClassVerb | None = Field(default=None, description='Only mentions saying this')
    kind: ID | None = Field(default=None, description='Only mentions of this kind (its id)')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only mentions of this kind (its key)')
    feature: str | None = Field(default=None, description='Only links to this feature of the kind (`general`, `soma`)')
    dataset: ID | None = Field(default=None, description='Only mentions from this array dataset: its anchors and its mask labels')
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='Only mentions from shapes of this annotation collection')
    annotation: ID | None = Field(default=None, description='Only mentions from this shape')
    anchor: ID | None = Field(default=None, description='Only mentions from this anchor')
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='Only mentions from anchors of this table dataset')
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='Only mentions from anchors of this sparse dataset')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, and_: 'ClassMentionFilter | None'=None, or_: 'ClassMentionFilter | None'=None, not_: 'ClassMentionFilter | None'=None, distinct: 'bool | None'=None, verb: 'ClassVerb | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, feature: 'str | None'=None, dataset: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, anchor: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
ClassMentionFilter.model_rebuild()
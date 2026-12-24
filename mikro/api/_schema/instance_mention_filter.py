from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .entity_filter import UnderwentInput
from .enums import InstanceVerb

class InstanceMentionFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    and_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    verb: InstanceVerb | None = Field(default=None, description='Only mentions saying this')
    entity: ID | None = Field(default=None, description='Only mentions of this entity')
    feature: str | None = Field(default=None, description='Only links to this feature (`general`, `soma`, `ais.start`)')
    within: ID | None = Field(default=None, description='Only mentions of this entity or anything it is made of: all data of Mouse 7, its slices and cells')
    measurement: ID | None = Field(default=None, description='Only data acquired by this measurement')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only mentions of entities of this kind (its key)')
    dataset: ID | None = Field(default=None, description='Only mentions from this array dataset: its anchors and its mask labels')
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='Only mentions from shapes of this annotation collection')
    annotation: ID | None = Field(default=None, description='Only mentions from this shape')
    anchor: ID | None = Field(default=None, description='Only mentions from this anchor')
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='Only mentions from anchors of this table dataset')
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='Only mentions from anchors of this sparse dataset')
    scalar: ID | None = Field(default=None, description='Only mentions from this scalar')
    project: ID | None = Field(default=None, description="Only mentions of a project's entities and their parts")
    underwent: 'UnderwentInput | None' = Field(default=None, description='Only mentions of entities that underwent a protocol')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, and_: 'InstanceMentionFilter | None'=None, or_: 'InstanceMentionFilter | None'=None, not_: 'InstanceMentionFilter | None'=None, distinct: 'bool | None'=None, verb: 'InstanceVerb | None'=None, entity: 'IDCoercible | None'=None, feature: 'str | None'=None, within: 'IDCoercible | None'=None, measurement: 'IDCoercible | None'=None, kind_key: 'str | None'=None, dataset: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, anchor: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None, scalar: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None, underwent: 'UnderwentInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
InstanceMentionFilter.model_rebuild()
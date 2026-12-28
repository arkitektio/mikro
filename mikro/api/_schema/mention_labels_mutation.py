from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .class_mention import ClassMention
from .documents import _fragment_ClassMention, _fragment_InstanceMention
from .instance_mention import InstanceMention

class LabelClassInput(_DeferredModel):
    """One mask value and the kind it classifies"""
    label: int
    kind_key: str = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey')
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelInstanceInput(_DeferredModel):
    """One mask value and the entity it marks"""
    label: int
    entity: ID

    @_signature_only
    def __init__(self, *, label: 'int', entity: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MentionLabelsInput(_DeferredModel):
    """A whole mask's labels in one call"""
    segmentation: ID = Field(description="The anchor carrying the mask's Segmentation spoke")
    instances: tuple[LabelInstanceInput, ...] | None = None
    classes: tuple[LabelClassInput, ...] | None = None
    feature: Annotated[str | None, GraphQLDefault('general'), BeforeValidator(_not_null)] = Field(default=None, description='The feature every label is (`general`, `soma`): stated once for the whole mask')
    'The feature every label is (`general`, `soma`): stated once for the whole mask\nDefault: general'

    @_signature_only
    def __init__(self, *, segmentation: 'IDCoercible', instances: 'Iterable[LabelInstanceInput] | None'=None, classes: 'Iterable[LabelClassInput] | None'=None, feature: 'str'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MentionLabelsMutationMentionLabels(_DeferredModel):
    """The mentions a mask's labels made"""
    typename: Literal['LabelMentions'] = Field(alias='__typename', default='LabelMentions', exclude=True)
    instances: tuple[InstanceMention, ...]
    classes: tuple[ClassMention, ...]
    model_config = ConfigDict(frozen=True)

class MentionLabelsMutation(_DeferredModel):
    """ A whole mask in one call: instance labels to entities, class labels to kinds."""
    mention_labels: MentionLabelsMutationMentionLabels = Field(alias='mentionLabels')
    "Mention a whole mask's labels: instance labels MARK entities, semantic ones CLASSIFY kinds"

    class Arguments(_DeferredModel):
        input: MentionLabelsInput

    class Meta:
        document = '\n\n'.join((_fragment_ClassMention, _fragment_InstanceMention, 'mutation MentionLabels($input: MentionLabelsInput!) {\n  mentionLabels(input: $input) {\n    instances {\n      ...InstanceMention\n      __typename\n    }\n    classes {\n      ...ClassMention\n      __typename\n    }\n    __typename\n  }\n}'))
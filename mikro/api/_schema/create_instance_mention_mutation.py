from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .documents import _fragment_InstanceMention
from .enums import InstanceVerb
from .instance_mention import InstanceMention
from .mention_source_input import MentionSourceInput

class CreateInstanceMentionInput(BaseModel):
    """Acquired data of a SPECIMEN (MEASURES: an anchor or a scalar), or where a thing is (MARKS: a shape or an instance-mask label). The thing is `entity`, or one made with it from `newEntity`"""
    verb: InstanceVerb
    source: 'MentionSourceInput'
    entity: ID | None = Field(default=None, description='The thing; or `newEntity`')
    new_entity: 'NewEntityInput | None' = Field(validation_alias=AliasChoices('new_entity', 'newEntity'), serialization_alias='newEntity', default=None, description='A new thing, made with this mention; or `entity`')
    measurement: ID | None = Field(default=None, description="(MEASURES) The measurement that acquired the data (default: its other data's, else a new one over its acquisition window)")
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description='Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)')
    'Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)\nDefault: general'
    place: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays')
    '(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays\nDefault: False'

    @_signature_only
    def __init__(self, *, verb: 'InstanceVerb', source: 'MentionSourceInput', entity: 'IDCoercible | None'=None, new_entity: 'NewEntityInput | None'=None, measurement: 'IDCoercible | None'=None, feature: 'str | None'=None, place: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NewEntityInput(BaseModel):
    """A thing made with its first mention, in the same transaction: a mention refused takes it back"""
    kind: ID | None = Field(default=None, description='Its kind, by id')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Its kind, by key; a new one is a STRUCTURE for a MARKS, a SPECIMEN for a MEASURES')
    name: str | None = Field(default=None, description="Its name; left out, its kind's next (`Neuron 8`), picked with the kind locked so two at once never share one")
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='What it is in; left out, for a MARKS of a kind that is not measured, the sample the data under the source measures (the most specific, nearest one; several are refused, none leaves it in nothing)')

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, name: 'str | None'=None, part_of: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    create_instance_mention: InstanceMention = Field(alias='createInstanceMention')
    'Say data is about a thing (MEASURES) or shows where it is (MARKS)'

    class Arguments(BaseModel):
        input: CreateInstanceMentionInput

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, 'mutation CreateInstanceMention($input: CreateInstanceMentionInput!) {\n  createInstanceMention(input: $input) {\n    ...InstanceMention\n    __typename\n  }\n}'))
CreateInstanceMentionInput.model_rebuild()
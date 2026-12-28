from datetime import datetime
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_InstanceMention
from .enums import InstanceVerb
from .instance_mention import InstanceMention
from .mention_source_input import MentionSourceInput

class CreateInstanceMentionInput(_DeferredModel):
    """Acquired data of a SPECIMEN (MEASURES: an anchor or a scalar), or where a thing is (MARKS: a shape or an instance-mask label). The thing is `entity`, or one made with it from `newEntity`"""
    verb: InstanceVerb
    source: 'MentionSourceInput'
    entity: ID | None = Field(default=None, description='The thing; or `newEntity`')
    new_entity: 'NewEntityInput | None' = Field(validation_alias=AliasChoices('new_entity', 'newEntity'), serialization_alias='newEntity', default=None, description='A new thing, made with this mention; or `entity`')
    measurement: ID | None = Field(default=None, description="(MEASURES) The measurement that acquired the data (default: its other data's, else a new one over the time it was recorded in)")
    start: datetime | None = Field(default=None, description='(MEASURES) When the data was taken, for data whose recording does not say: the start of the new measurement. Refused when the time is known, or a measurement has the data already')
    end: datetime | None = Field(default=None, description='(MEASURES) Until when, given with `start`')
    feature: Annotated[str | None, GraphQLDefault('general'), BeforeValidator(_not_null)] = Field(default=None, description='Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)')
    'Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)\nDefault: general'
    place: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays')
    '(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays\nDefault: False'

    @_signature_only
    def __init__(self, *, verb: 'InstanceVerb', source: 'MentionSourceInput', entity: 'IDCoercible | None'=None, new_entity: 'NewEntityInput | None'=None, measurement: 'IDCoercible | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, feature: 'str'=..., place: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NewEntityInput(_DeferredModel):
    """A thing made with its first mention, in the same transaction: a mention refused takes it back"""
    kind: ID | None = Field(default=None, description='Its kind, by id')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Its kind, by key; a new one is a STRUCTURE for a MARKS, a SPECIMEN for a MEASURES')
    name: str | None = Field(default=None, description="Its name; left out, its kind's next (`Neuron 8`), picked with the kind locked so two at once never share one")
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='What it is in; left out, for a MARKS of a kind that is not measured, the sample the data under the source measures (the most specific, nearest one; several are refused, none leaves it in nothing)')

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, name: 'str | None'=None, part_of: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateInstanceMentionMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_instance_mention: InstanceMention = Field(alias='createInstanceMention')
    'Say data is about a thing (MEASURES) or shows where it is (MARKS)'

    class Arguments(_DeferredModel):
        input: CreateInstanceMentionInput

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, 'mutation CreateInstanceMention($input: CreateInstanceMentionInput!) {\n  createInstanceMention(input: $input) {\n    ...InstanceMention\n    __typename\n  }\n}'))
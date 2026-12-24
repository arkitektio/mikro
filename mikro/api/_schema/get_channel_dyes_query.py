from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .enums import ChannelEvidence

class GetChannelDyesQueryChannelLabellingChannelsFluorophoresKind(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsFluorophores(BaseModel):
    typename: Literal['DetectedFluorophore'] = Field(alias='__typename', default='DetectedFluorophore', exclude=True)
    kind: GetChannelDyesQueryChannelLabellingChannelsFluorophoresKind
    source: ChannelEvidence
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsShowsKind(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsShows(BaseModel):
    typename: Literal['ShownKind'] = Field(alias='__typename', default='ShownKind', exclude=True)
    kind: GetChannelDyesQueryChannelLabellingChannelsShowsKind
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannels(BaseModel):
    typename: Literal['ChannelReading'] = Field(alias='__typename', default='ChannelReading', exclude=True)
    index: int | None = Field(default=None)
    'Its index on the `c` axis; null for a dataset without one'
    fluorophores: tuple[GetChannelDyesQueryChannelLabellingChannelsFluorophores, ...]
    'What it detects: fluorophores; on a transmitted-light channel, stains'
    shows: tuple[GetChannelDyesQueryChannelLabellingChannelsShows, ...]
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabelling(BaseModel):
    typename: Literal['ChannelLabelling'] = Field(alias='__typename', default='ChannelLabelling', exclude=True)
    channels: tuple[GetChannelDyesQueryChannelLabellingChannels, ...]
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQuery(BaseModel):
    """ Each channel's dye and what it shows, as the server computes them (nothing stored)."""
    channel_labelling: GetChannelDyesQueryChannelLabelling = Field(alias='channelLabelling')
    "What each channel of a dataset shows, computed from its stains: its fluorophore (asserted, named or matched by spectrum) and where the reagents' bonds lead from it. Nothing is stored; a contradicting LABELS is reported"

    class Arguments(BaseModel):
        dataset: ID

    class Meta:
        document = 'query GetChannelDyes($dataset: ID!) {\n  channelLabelling(dataset: $dataset) {\n    channels {\n      index\n      fluorophores {\n        kind {\n          id\n          label\n          __typename\n        }\n        source\n        __typename\n      }\n      shows {\n        kind {\n          id\n          label\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'
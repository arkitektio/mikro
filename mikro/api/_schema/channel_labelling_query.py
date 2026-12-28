from datetime import datetime
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .enums import ChannelEvidence

class ChannelLabellingQueryChannelLabellingEntities(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingDyesKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingDyesEvents(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    start: datetime | None = Field(default=None)
    'When it began; null when no one knows'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingDyesCarriedBy(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingDyes(_DeferredModel):
    """A fluorophore or stain on the sample when it was imaged, and how it got there"""
    typename: Literal['SampleDye'] = Field(alias='__typename', default='SampleDye', exclude=True)
    kind: ChannelLabellingQueryChannelLabellingDyesKind
    events: tuple[ChannelLabellingQueryChannelLabellingDyesEvents, ...]
    'The events that put it on, by itself or in a reagent, oldest first'
    carried_by: tuple[ChannelLabellingQueryChannelLabellingDyesCarriedBy, ...] = Field(alias='carriedBy')
    'What has it without anyone putting it on: the sample, what it is part of, or what that was made from (a mouse whose cells make YFP)'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsAnchor(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsFluorophoresKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsFluorophores(_DeferredModel):
    """A fluorophore or stain a channel detects, and how that is known"""
    typename: Literal['DetectedFluorophore'] = Field(alias='__typename', default='DetectedFluorophore', exclude=True)
    kind: ChannelLabellingQueryChannelLabellingChannelsFluorophoresKind
    source: ChannelEvidence
    reason: str | None = Field(default=None)
    "(SPECTRUM) How well the channel's light excites it, and how much of its glow is let through"
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsCandidates(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsVia(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsPath(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShows(_DeferredModel):
    """A kind a channel shows, and how that is known"""
    typename: Literal['ShownKind'] = Field(alias='__typename', default='ShownKind', exclude=True)
    kind: ChannelLabellingQueryChannelLabellingChannelsShowsKind
    source: ChannelEvidence
    via: ChannelLabellingQueryChannelLabellingChannelsShowsVia | None = Field(default=None)
    'The fluorophore or stain it shows through'
    path: tuple[ChannelLabellingQueryChannelLabellingChannelsShowsPath, ...]
    'From the fluorophore or stain to the kind: it, then each reagent in the chain'
    asserted: bool
    'A stored LABELS says so too (redundant when DERIVED)'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannels(_DeferredModel):
    """One channel: what it detects and what it shows"""
    typename: Literal['ChannelReading'] = Field(alias='__typename', default='ChannelReading', exclude=True)
    index: int | None = Field(default=None)
    'Its index on the `c` axis; null for a dataset without one'
    name: str | None = Field(default=None)
    'Its recorded label'
    anchor: ChannelLabellingQueryChannelLabellingChannelsAnchor | None = Field(default=None)
    'Its anchor, once anything was said about it'
    fluorophores: tuple[ChannelLabellingQueryChannelLabellingChannelsFluorophores, ...]
    'What it detects: fluorophores; on a transmitted-light channel, stains'
    candidates: tuple[ChannelLabellingQueryChannelLabellingChannelsCandidates, ...]
    'Undecided: the fluorophores on the sample its light could show, the best first. Settle with a DETECTS mention'
    shows: tuple[ChannelLabellingQueryChannelLabellingChannelsShows, ...]
    conflict: str | None = Field(default=None)
    'A stored LABELS the records contradict'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabelling(_DeferredModel):
    """What each channel of a dataset shows, computed from the records"""
    typename: Literal['ChannelLabelling'] = Field(alias='__typename', default='ChannelLabelling', exclude=True)
    acquired_at: datetime | None = Field(default=None, alias='acquiredAt')
    'When it was acquired; null means unknown, so every event counted'
    entities: tuple[ChannelLabellingQueryChannelLabellingEntities, ...]
    'What the dataset measures'
    dyes: tuple[ChannelLabellingQueryChannelLabellingDyes, ...]
    'Every fluorophore and stain on the sample then, whether a channel shows it or not. Empty: none is on record'
    channels: tuple[ChannelLabellingQueryChannelLabellingChannels, ...]
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQuery(_DeferredModel):
    """ What each channel shows, computed from stains: nothing stored."""
    channel_labelling: ChannelLabellingQueryChannelLabelling = Field(alias='channelLabelling')
    "What each channel of a dataset shows, computed from its stains: its fluorophore (asserted, or the one on the sample its recorded light excites and lets through) and where the reagents' bonds lead from it. Nothing is stored; a contradicting LABELS is reported"

    class Arguments(_DeferredModel):
        dataset: ID

    class Meta:
        document = 'query ChannelLabelling($dataset: ID!) {\n  channelLabelling(dataset: $dataset) {\n    acquiredAt\n    entities {\n      id\n      name\n      __typename\n    }\n    dyes {\n      kind {\n        id\n        key\n        __typename\n      }\n      events {\n        id\n        start\n        __typename\n      }\n      carriedBy {\n        id\n        name\n        __typename\n      }\n      __typename\n    }\n    channels {\n      index\n      name\n      anchor {\n        id\n        __typename\n      }\n      fluorophores {\n        kind {\n          id\n          key\n          __typename\n        }\n        source\n        reason\n        __typename\n      }\n      candidates {\n        id\n        key\n        __typename\n      }\n      shows {\n        kind {\n          id\n          key\n          __typename\n        }\n        source\n        via {\n          id\n          key\n          __typename\n        }\n        path {\n          id\n          key\n          __typename\n        }\n        asserted\n        __typename\n      }\n      conflict\n      __typename\n    }\n    __typename\n  }\n}'
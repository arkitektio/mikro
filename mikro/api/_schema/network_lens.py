from mikro.traits import MikroFetchable, NetworkCollectionTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_NetworkLens, _fragment_Window
from .enums import LensKind
from .window import Window

class NetworkLensNetworkCollection(NetworkCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class NetworkLens(MikroFetchable, _DeferredModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    network_collection: NetworkLensNetworkCollection = Field(alias='networkCollection')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_NetworkLens))
        name = 'NetworkLens'
        type = 'NetworkLens'
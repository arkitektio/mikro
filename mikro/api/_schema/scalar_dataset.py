from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ScalarDataset
from .enums import Origin

class ScalarDatasetSupersedes(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ScalarDataset(MikroFetchable, _DeferredModel):
    """One value about one thing: a quantity (magnitude + unit) or a code, in a space of its own with no axes. `derivedFrom` names what it was computed from. Immutable: a correction supersedes it"""
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    key: str
    'What was measured, namespaced by who measured it: `ais_suite/ais_length`, or `org/cluster_count` for what people enter'
    magnitude: float | None = Field(default=None)
    '(quantity) The number, in `unit`'
    unit: str | None = Field(default=None)
    '(quantity) The unit of `magnitude`, as pint reads it'
    code: str | None = Field(default=None)
    '(code) An opaque category a process emitted'
    origin: Origin
    'JUDGED when a person said it (`judgedFrom`), COMPUTED otherwise'
    supersedes: ScalarDatasetSupersedes | None = Field(default=None)
    'The scalar this one corrects'
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ScalarDataset
        name = 'ScalarDataset'
        type = 'ScalarDataset'
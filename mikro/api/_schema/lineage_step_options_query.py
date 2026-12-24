from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel

class LineageStepOptionsQueryLineageStepOptionsApps(_DeferredModel):
    """An app the organization's data was made with, and how much of it"""
    typename: Literal['CreatingApp'] = Field(alias='__typename', default='CreatingApp', exclude=True)
    identifier: str
    "The app's identifier, as `RootFilter.app` takes it"
    count: int
    'How many it made: of what `roots` lists, or of the asked kind'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQueryLineageStepOptionsActions(_DeferredModel):
    """An action the organization's tasks ran, and how often"""
    typename: Literal['CreatingAction'] = Field(alias='__typename', default='CreatingAction', exclude=True)
    hash: str
    "The action's hash, as `LineageStepInput.action` takes it"
    name: str | None = Field(default=None)
    'Its name when a task last ran it, if the token said'
    count: int
    'How many tasks ran it here'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQueryLineageStepOptions(_DeferredModel):
    """What a step of a lineage path can ask anywhere in the organization"""
    typename: Literal['LineageStepOptions'] = Field(alias='__typename', default='LineageStepOptions', exclude=True)
    apps: tuple[LineageStepOptionsQueryLineageStepOptionsApps, ...]
    'The apps any of its data was made with, most first'
    actions: tuple[LineageStepOptionsQueryLineageStepOptionsActions, ...]
    'The actions its tasks ran, most first'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQuery(_DeferredModel):
    """ What a path step can ask anywhere: the apps data was made with, the actions its tasks ran."""
    lineage_step_options: LineageStepOptionsQueryLineageStepOptions = Field(alias='lineageStepOptions')
    'What a step of a lineage path (`derivedLineage`, `RootFilter.derived`) can ask anywhere in the organization: the apps any of its data was made with and the actions its tasks ran, most first. Where a root is at hand, its own lineage says it more narrowly'

    class Arguments(_DeferredModel):
        pass

    class Meta:
        document = 'query LineageStepOptions {\n  lineageStepOptions {\n    apps {\n      identifier\n      count\n      __typename\n    }\n    actions {\n      hash\n      name\n      count\n      __typename\n    }\n    __typename\n  }\n}'
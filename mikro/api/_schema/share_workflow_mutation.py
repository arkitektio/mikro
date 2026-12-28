from mikro.traits import MikroFetchable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_WorkflowShare

class ShareWorkflowInput(_DeferredModel):
    """Put what a workflow created in a collaboration, as it is now"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    root_task: ID = Field(validation_alias=AliasChoices('root_task', 'rootTask'), serialization_alias='rootTask', description='The workflow: the id of the task a person started, the root of every task it caused')
    dry_run: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('dry_run', 'dryRun'), serialization_alias='dryRun', default=None, description='Only say what would be put in, and what left out')
    'Only say what would be put in, and what left out\nDefault: False'
    name: str | None = Field(default=None, description="The collaboration's name, kept here when this puts the first things in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', root_task: 'IDCoercible', dry_run: 'bool'=..., name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WorkflowShareAdded(_DeferredModel):
    """An object, by its structure and id"""
    typename: Literal['SharedObject'] = Field(alias='__typename', default='SharedObject', exclude=True)
    identifier: str | None = Field(default=None)
    'The structure the object is known by: @mikro/scene'
    object: ID
    "The object's id"
    model_config = ConfigDict(frozen=True)

class WorkflowShareSkipped(_DeferredModel):
    """Created in the workflow, but part of something made before it that is not shared: left out"""
    typename: Literal['SkippedObject'] = Field(alias='__typename', default='SkippedObject', exclude=True)
    identifier: str | None = Field(default=None)
    'The structure the object is known by'
    object: ID
    "The object's id"
    whole_identifier: str | None = Field(default=None, alias='wholeIdentifier')
    'The structure of what it is part of'
    whole: ID
    'The id of what it is part of: put that in, and share the workflow again, to bring it'
    model_config = ConfigDict(frozen=True)

class WorkflowShare(MikroFetchable, _DeferredModel):
    """What sharing a workflow put in a collaboration here (or, tried, would put in)"""
    typename: Literal['WorkflowShare'] = Field(alias='__typename', default='WorkflowShare', exclude=True)
    collaboration: ID
    "The collaboration's key"
    dry_run: bool = Field(alias='dryRun')
    'Whether nothing was written'
    added: tuple[WorkflowShareAdded, ...]
    'Put in, with what each needs to be seen'
    covered: int
    'How many parts came along with their whole, without being put in themselves'
    skipped: tuple[WorkflowShareSkipped, ...]
    'Left out: parts of something made before the workflow and not shared'
    unknown: tuple[str, ...]
    'Structures here that cannot say what created their objects: not looked at'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_WorkflowShare
        name = 'WorkflowShare'
        type = 'WorkflowShare'

class ShareWorkflowMutation(_DeferredModel):
    """No documentation found for this operation."""
    share_workflow: WorkflowShare = Field(alias='shareWorkflow')
    'Put what a workflow (its root task) created in mikro in a collaboration, as it is now: a whole goes in, its parts come along, and a part of something made before the workflow and not shared is left out and reported. `dryRun` only says what would be. What the workflow makes later is not in it: share it again'

    class Arguments(_DeferredModel):
        input: ShareWorkflowInput

    class Meta:
        document = '\n\n'.join((_fragment_WorkflowShare, 'mutation ShareWorkflow($input: ShareWorkflowInput!) {\n  shareWorkflow(input: $input) {\n    ...WorkflowShare\n    __typename\n  }\n}'))
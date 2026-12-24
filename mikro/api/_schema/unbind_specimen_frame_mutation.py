from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class UnbindSpecimenFrameInput(_DeferredModel):
    """Unbind a frame from its specimen; a main one passes to its earliest other"""
    frame: ID

    @_signature_only
    def __init__(self, *, frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnbindSpecimenFrameMutation(_DeferredModel):
    """No documentation found for this operation."""
    unbind_specimen_frame: Entity = Field(alias='unbindSpecimenFrame')
    'Unbind a frame from its specimen'

    class Arguments(_DeferredModel):
        input: UnbindSpecimenFrameInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'mutation UnbindSpecimenFrame($input: UnbindSpecimenFrameInput!) {\n  unbindSpecimenFrame(input: $input) {\n    ...Entity\n    __typename\n  }\n}'))
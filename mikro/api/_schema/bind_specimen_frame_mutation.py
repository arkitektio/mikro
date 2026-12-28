from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_SpecimenFrame
from .specimen_frame import SpecimenFrame

class BindSpecimenFrameInput(_DeferredModel):
    """Bind a frame to a specimen: the specimen at that event, in 3D. Its first frame becomes its main one"""
    entity: ID
    frame: ID = Field(description='The coordinate system')
    event: ID | None = Field(default=None, description='When: the session it was measured at')
    main: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='Make it the main frame its other frames align to')
    'Make it the main frame its other frames align to\nDefault: False'

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', frame: 'IDCoercible', event: 'IDCoercible | None'=None, main: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BindSpecimenFrameMutation(_DeferredModel):
    """ The frame becomes the specimen at that event; its first is its main one."""
    bind_specimen_frame: SpecimenFrame = Field(alias='bindSpecimenFrame')
    'Bind a frame to a specimen at an event; structures and reagents have none'

    class Arguments(_DeferredModel):
        input: BindSpecimenFrameInput

    class Meta:
        document = '\n\n'.join((_fragment_SpecimenFrame, 'mutation BindSpecimenFrame($input: BindSpecimenFrameInput!) {\n  bindSpecimenFrame(input: $input) {\n    ...SpecimenFrame\n    __typename\n  }\n}'))
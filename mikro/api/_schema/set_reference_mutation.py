from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class SetReferenceInput(_DeferredModel):
    """Give an entity its code, once: a study code from the clinic's key list (`epigliom:EPI-017`), never a patient number"""
    entity: ID
    reference: str = Field(description="A URI (`epigliom:EPI-017`) is global per organization, a plain key your app's")

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', reference: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetReferenceMutation(_DeferredModel):
    """ A code from the clinic's key list, set once (never a patient number)."""
    set_reference: Entity = Field(alias='setReference')
    'Give an entity its code, once (a study code, never a patient number)'

    class Arguments(_DeferredModel):
        input: SetReferenceInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'mutation SetReference($input: SetReferenceInput!) {\n  setReference(input: $input) {\n    ...Entity\n    __typename\n  }\n}'))
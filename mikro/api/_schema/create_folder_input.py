from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class CreateFolderInput(BaseModel):
    """Input for creating a new folder to organize images and files"""
    name: str = Field(description='The name of the folder')
    parent: ID | None = Field(default=None, description='The ID of the parent folder to nest this folder under')

    @_signature_only
    def __init__(self, *, name: 'str', parent: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .atlas_volume import AtlasVolume
from .base import _signature_only
from .documents import _fragment_AtlasVolume
from .enums import VolumeRole

class AddAtlasVolumeInput(BaseModel):
    """Add a dataset to an atlas. An ANNOTATION volume must already key the structure table"""
    atlas: ID
    dataset: ID
    role: VolumeRole
    resolution: float | None = Field(default=None, description="Voxel size in the frame's length unit")

    @_signature_only
    def __init__(self, *, atlas: 'IDCoercible', dataset: 'IDCoercible', role: 'VolumeRole', resolution: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AddAtlasVolumeMutation(BaseModel):
    """No documentation found for this operation."""
    add_atlas_volume: AtlasVolume = Field(alias='addAtlasVolume')
    'Add a template or annotation volume to an atlas'

    class Arguments(BaseModel):
        input: AddAtlasVolumeInput

    class Meta:
        document = '\n\n'.join((_fragment_AtlasVolume, 'mutation AddAtlasVolume($input: AddAtlasVolumeInput!) {\n  addAtlasVolume(input: $input) {\n    ...AtlasVolume\n    __typename\n  }\n}'))
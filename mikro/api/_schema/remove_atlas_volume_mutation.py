from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class RemoveAtlasVolumeInput(_DeferredModel):
    """Remove a volume from its atlas; the dataset stays"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RemoveAtlasVolumeMutation(_DeferredModel):
    """No documentation found for this operation."""
    remove_atlas_volume: ID = Field(alias='removeAtlasVolume')
    'Remove a volume from its atlas'

    class Arguments(_DeferredModel):
        input: RemoveAtlasVolumeInput

    class Meta:
        document = 'mutation RemoveAtlasVolume($input: RemoveAtlasVolumeInput!) {\n  removeAtlasVolume(input: $input)\n}'
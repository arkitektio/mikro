from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .atlas import Atlas
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart

class UpdateAtlasInput(_DeferredModel):
    """Rename or redescribe an atlas, or say which species it maps"""
    id: ID
    name: str | None = None
    key: str | None = Field(default=None, description='Which atlas it is, the same in every deployment')
    version: str | None = None
    description: str | None = None
    source: str | None = None
    species: ID | None = Field(default=None, description='The kind of specimen it maps; null clears it')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, key: 'str | None'=None, version: 'str | None'=None, description: 'str | None'=None, source: 'str | None'=None, species: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAtlasMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_atlas: Atlas = Field(alias='updateAtlas')
    'Rename or redescribe an atlas'

    class Arguments(_DeferredModel):
        input: UpdateAtlasInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas, 'mutation UpdateAtlas($input: UpdateAtlasInput!) {\n  updateAtlas(input: $input) {\n    ...Atlas\n    __typename\n  }\n}'))
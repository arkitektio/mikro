from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .atlas import Atlas
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart

class CreateAtlasInput(_DeferredModel):
    """An atlas over a shared frame; its structures are the rows of its structure table. With a `reference`, returns the atlas already holding it"""
    name: str
    frame: ID = Field(description='The shared coordinate system its volumes are registered into')
    structure_table: ID | None = Field(validation_alias=AliasChoices('structure_table', 'structureTable'), serialization_alias='structureTable', default=None, description='A table dataset whose one coordinate is an INDEX column: the structure index. A PARENT column makes it a tree. None: a template (MNI152), no structures')
    version: str | None = None
    description: str | None = None
    source: str | None = None
    reference: str | None = None
    species: ID | None = Field(default=None, description='The kind of specimen it maps (Mouse); an entity finds its atlas up its part_of chain')
    key: str | None = Field(default=None, description='Which atlas it is, the same in every deployment (`allen_mouse`): `@mikro/atlas`. Default: the name a URI reference carries (`brainglobe:allen_mouse/v1.2`: `allen_mouse`)')

    @_signature_only
    def __init__(self, *, name: 'str', frame: 'IDCoercible', structure_table: 'IDCoercible | None'=None, version: 'str | None'=None, description: 'str | None'=None, source: 'str | None'=None, reference: 'str | None'=None, species: 'IDCoercible | None'=None, key: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAtlasMutation(_DeferredModel):
    """ With `reference`, get-or-create: the same reference names the same atlas."""
    create_atlas: Atlas = Field(alias='createAtlas')
    'Create an atlas over a structure table; with a `reference`, return the one holding it'

    class Arguments(_DeferredModel):
        input: CreateAtlasInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas, 'mutation CreateAtlas($input: CreateAtlasInput!) {\n  createAtlas(input: $input) {\n    ...Atlas\n    __typename\n  }\n}'))
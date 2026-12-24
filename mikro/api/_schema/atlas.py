from mikro.traits import CoordinateSystemTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .atlas_volume import AtlasVolume
from .base import _DeferredModel
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .table_dataset import TableDataset

class AtlasSpecies(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AtlasFrame(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class Atlas(MikroFetchable, _DeferredModel):
    """An atlas: a shared frame, the volumes registered into it, and the structure table its annotation volumes key"""
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    version: str | None = Field(default=None)
    description: str | None = Field(default=None)
    source: str | None = Field(default=None)
    reference: str | None = Field(default=None)
    species: AtlasSpecies | None = Field(default=None)
    'The kind of specimen it maps (Mouse)'
    frame: AtlasFrame
    'The shared space samples align to'
    structure_table: TableDataset | None = Field(default=None, alias='structureTable')
    'One row per structure; its INDEX axis is the structure space, its PARENT column the tree'
    volumes: tuple[AtlasVolume, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas))
        name = 'Atlas'
        type = 'Atlas'
from pydantic import Field
from rath.scalars import ID
from .atlas import Atlas
from .base import _DeferredModel
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart

class SuggestedAtlasesQuery(_DeferredModel):
    """ The species' atlases for what a dataset measures (or an entity), the one already used first."""
    suggested_atlases: tuple[Atlas, ...] = Field(alias='suggestedAtlases')
    "Atlases of the species of what a dataset measures, or of an entity, found up its part_of chain; the one its subject's other data is registered in comes first"

    class Arguments(_DeferredModel):
        dataset: ID | None = Field(default=None)
        entity: ID | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas, 'query SuggestedAtlases($dataset: ID, $entity: ID) {\n  suggestedAtlases(dataset: $dataset, entity: $entity) {\n    ...Atlas\n    __typename\n  }\n}'))
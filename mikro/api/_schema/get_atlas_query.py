from rath.scalars import ID
from .atlas import Atlas
from .base import _DeferredModel
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart

class GetAtlasQuery(_DeferredModel):
    """No documentation found for this operation."""
    atlas: Atlas
    'Get an atlas by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas, 'query GetAtlas($id: ID!) {\n  atlas(id: $id) {\n    ...Atlas\n    __typename\n  }\n}'))
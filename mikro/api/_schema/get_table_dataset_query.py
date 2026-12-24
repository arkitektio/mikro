from pydantic import BaseModel, Field
from rath.scalars import ID
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .table_dataset import TableDataset

class GetTableDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    table_dataset: TableDataset = Field(alias='tableDataset')
    'Get a single table dataset by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'query GetTableDataset($id: ID!) {\n  tableDataset(id: $id) {\n    ...TableDataset\n    __typename\n  }\n}'))
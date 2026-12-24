from mikro.traits import HasParquetStoreAccesor, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_ParquetStore

class ParquetStore(HasParquetStoreAccesor, MikroFetchable, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/parquetstore']] = '@mikro/parquetstore'
    typename: Literal['ParquetStore'] = Field(alias='__typename', default='ParquetStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ParquetStore
        name = 'ParquetStore'
        type = 'ParquetStore'
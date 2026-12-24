from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset

class ProjectScalarsQueryProject(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    scalars: tuple[ScalarDataset, ...]
    'Scalars about its entities and their parts: measuring them, or computed one hop from data that does'
    model_config = ConfigDict(frozen=True)

class ProjectScalarsQuery(_DeferredModel):
    """No documentation found for this operation."""
    project: ProjectScalarsQueryProject
    'Get a project by ID'

    class Arguments(_DeferredModel):
        id: ID
        key: str | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'query ProjectScalars($id: ID!, $key: String) {\n  project(id: $id) {\n    scalars(key: $key) {\n      ...ScalarDataset\n      __typename\n    }\n    __typename\n  }\n}'))
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_MeasuredNode
from .measured_node import MeasuredNode

class ProjectMeasuredQueryProject(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    measured: tuple[MeasuredNode, ...]
    'What was measured from the data pointing at its entities and their parts (MEASURED derivation edges), and from what was made from that data. Walked on every read, nothing stored; the first 100 pieces of data count'
    model_config = ConfigDict(frozen=True)

class ProjectMeasuredQuery(_DeferredModel):
    """No documentation found for this operation."""
    project: ProjectMeasuredQueryProject
    'Get a project by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_MeasuredNode, 'query ProjectMeasured($id: ID!) {\n  project(id: $id) {\n    measured {\n      ...MeasuredNode\n      __typename\n    }\n    __typename\n  }\n}'))
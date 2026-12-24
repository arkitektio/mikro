from mikro.traits import AnnotationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchAnnotationsQueryOptions(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAnnotationsQuery(_DeferredModel):
    """ What a port's picker asks. `$requires` is the port's own constraints, handed on
 unchanged by the frontend, so a port typed on paths is offered the paths."""
    options: tuple[SearchAnnotationsQueryOptions, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchAnnotations($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: annotations(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .color_by_option import ColorByOption
from .documents import _fragment_ColorByOption, _fragment_ColumnOptionJoinStep

class AnnotationColorByOptionsQueryAnnotationCollection(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    color_by_options: tuple[ColorByOption, ...] = Field(alias='colorByOptions')
    'Every column an annotation layer over this collection can be coloured by -- the same set `createAnnotationLayer(colorBys:)` accepts: tables this collection keys, never tables keyed by what the shapes were drawn over'
    model_config = ConfigDict(frozen=True)

class AnnotationColorByOptionsQuery(_DeferredModel):
    """ What an annotation layer over this collection may be coloured by: the tables it keys."""
    annotation_collection: AnnotationColorByOptionsQueryAnnotationCollection = Field(alias='annotationCollection')
    'Get a single annotation collection by ID'

    class Arguments(_DeferredModel):
        collection: ID
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_ColorByOption, 'query AnnotationColorByOptions($collection: ID!, $maxJoinDepth: Int! = 1) {\n  annotationCollection(id: $collection) {\n    colorByOptions(maxJoinDepth: $maxJoinDepth) {\n      ...ColorByOption\n      __typename\n    }\n    __typename\n  }\n}'))
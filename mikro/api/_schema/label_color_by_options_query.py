from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .color_by_option import ColorByOption
from .column_option_filter import ColumnOptionFilter
from .documents import _fragment_ColorByOption, _fragment_ColumnOptionJoinStep
from .offset_pagination_input import OffsetPaginationInput

class LabelColorByOptionsQuery(_DeferredModel):
    """ Rooted on a lens -- what a label layer over that lens can be coloured by."""
    label_color_by_options: tuple[ColorByOption, ...] = Field(alias='labelColorByOptions')
    "Every column a mask's objects can be coloured or filtered by: `colorByOptions` rooted on the lens a label layer renders instead of on a mesh collection, and the same answer for the same reason -- a mask's pixel values dereference into a table by exactly the FIELD edge a collection's ids do, so the walk, the measure-vs-categorical rule and the `joinPath` to pass back are one. **The set this returns is exactly the set `createLabelLayer(render: {colorBys: ...})` and `filterBys` accept.** The columns' *values* are not here: a picker wanting a class list or a numeric range reads them from the parquet it already has an `accessGrant` for"

    class Arguments(_DeferredModel):
        lens: ID
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_ColorByOption, 'query LabelColorByOptions($lens: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  labelColorByOptions(\n    lens: $lens\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...ColorByOption\n    __typename\n  }\n}'))
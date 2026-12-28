from pydantic import AliasChoices, BeforeValidator, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_MeasuredNode
from .lineage_root_input import LineageRootInput
from .measured_node import MeasuredNode

class MeasuredFromQuery(_DeferredModel):
    """ What was measured from data, and (viaDerived) from what was made from it."""
    measured: tuple[MeasuredNode, ...]
    'What was measured from each start: the children of its derivation edges declared MEASURED (a table of per-object intensities, a length, a count, a trace). With `viaDerived` (the default) also what was measured from anything made from it within `down` hops -- a deconvolution, a crop, a mask -- with `source` naming where. Computed on every read; nothing is stored'

    class Arguments(_DeferredModel):
        starts: list[LineageRootInput]
        via_derived: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('via_derived', 'viaDerived'), serialization_alias='viaDerived', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_MeasuredNode, 'query MeasuredFrom($starts: [LineageRootInput!]!, $viaDerived: Boolean! = true) {\n  measured(starts: $starts, viaDerived: $viaDerived) {\n    ...MeasuredNode\n    __typename\n  }\n}'))
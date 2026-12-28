from mikro.traits import MikroFetchable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_MarkingOption
from .enums import AnnotationKind
from .lineage_root_input import LineageRootInput

class MarkingOption(MikroFetchable, _DeferredModel):
    """One feature of one structure a shape about to be drawn may mark: `soma` of Neuron 7"""
    typename: Literal['MarkingOption'] = Field(alias='__typename', default='MarkingOption', exclude=True)
    value: str
    '`<entity id>:<feature key>`, as `featureOptions(values:)` takes it back'
    label: str
    "`soma of Neuron 7`; the thing's name for the whole of it"
    description: str | None = Field(default=None)
    'Its kind, why it is offered first (marked here, marked lately), and what the feature is'
    group: str
    "Its kind's label"
    entity: ID
    feature: str
    taken: bool
    'The feature is ONE and already marked: another mark is refused until that one is unlinked'
    marks: int
    'How many shapes and mask labels mark this feature of it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MarkingOption
        name = 'MarkingOption'
        type = 'MarkingOption'

class MarkingOptionsQuery(_DeferredModel):
    """ Before a shape is drawn: the structures' features in the sample it may mark."""
    marking_options: tuple[MarkingOption, ...] = Field(alias='markingOptions')
    "Before a shape is drawn: the features of the STRUCTUREs inside a sample whose kind declares them for a shape of `annotationKind` (a feature taking anything is not offered for it), as `soma of Neuron 7`, matching every word typed. The sample is `within`, or the one the data under `start` measures (the nearest, most specific; several are refused, naming them; none lists nothing). A feature whose linkables require descriptors is judged on what the shape will be: its kind, and the axes of its collection when `start` is a collection or a shape in one. Marked here (the collection's shapes), then marked lately, then newest; a feature that is ONE and marked is `taken` and last"

    class Arguments(_DeferredModel):
        start: LineageRootInput
        within: ID | None = Field(default=None)
        annotation_kind: AnnotationKind | None = Field(validation_alias=AliasChoices('annotation_kind', 'annotationKind'), serialization_alias='annotationKind', default=None)
        search: str | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('30'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_MarkingOption, 'query MarkingOptions($start: LineageRootInput!, $within: ID, $annotationKind: AnnotationKind, $search: String, $limit: Int! = 30) {\n  markingOptions(\n    start: $start\n    within: $within\n    annotationKind: $annotationKind\n    search: $search\n    limit: $limit\n  ) {\n    ...MarkingOption\n    __typename\n  }\n}'))
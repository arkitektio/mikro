from collections.abc import Iterable
from mikro.scalars import NumberRange
from mikro.traits import RangeInputTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import Origin, ReadoutAggregate, ReadoutSource, ReadoutWithin
from .readout_path_input import ReadoutPathInput

class ReadoutMeasureInput(_DeferredModel):
    """One measure of a readout: what it reads, on which feature, and how it makes one value"""
    key: str = Field(description='Its column: `ais_length`')
    label: str | None = None
    description: str | None = None
    feature: Annotated[str | None, GraphQLDefault('general'), BeforeValidator(_not_null)] = Field(default=None, description="The feature of the row's entity it reads: `ais`")
    "The feature of the row's entity it reads: `ais`\nDefault: general"
    source: ReadoutSource = Field(description="SCALAR: scalars of `source_key` about the feature (or derived from a shape that is it); ATTRIBUTE: the entity's attribute `source_key`; MARKS: how many places are it; TABLE: column `source_key` of the table the rows' path ends at")
    source_key: str | None = Field(validation_alias=AliasChoices('source_key', 'sourceKey'), serialization_alias='sourceKey', default=None, description="The scalars' key (`ais_suite/ais_length`), the attribute's, or (TABLE) the column's name as the table spells it")
    accepts: tuple['ReadoutScalarVariantInput', ...] | None = Field(default=None, description='(SCALAR) Instead of `sourceKey`: every variant the column reads, converted to its `unit`. The first names it')
    protocol: ID | None = Field(default=None, description='Only data recorded by a measurement following this protocol')
    unit: str | None = Field(default=None, description="The unit to give it in; the first value's when none")
    aggregate: Annotated[ReadoutAggregate | None, GraphQLDefault('ONLY'), BeforeValidator(_not_null)] = Field(default=None, description='How many values make one: ONLY refuses more than one, LATEST takes the newest, MEAN…')
    'How many values make one: ONLY refuses more than one, LATEST takes the newest, MEAN…\nDefault: ONLY'
    range: 'ReadoutRangeInput | None' = None
    within: Annotated[ReadoutWithin | None, GraphQLDefault('SELF'), BeforeValidator(_not_null)] = Field(default=None, description="SELF: the row's own feature; INSIDE: places inside the data the row is of, of `kind`'s `feature` (an AIS on an image of the sample)")
    "SELF: the row's own feature; INSIDE: places inside the data the row is of, of `kind`'s `feature` (an AIS on an image of the sample)\nDefault: SELF"
    kind: ID | None = Field(default=None, description="Within INSIDE: the kind whose feature the places are (an AIS is a Neuron's)")
    path: 'ReadoutPathInput | None' = Field(default=None, description="(SCALAR, TABLE) Where its value lies: from the data measuring its feature, down these steps (the feature and protocol are the path's). A TABLE column without one, or down the rows' own path, reads the rows' table row by row")

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, description: 'str | None'=None, feature: 'str'=..., source: 'ReadoutSource', source_key: 'str | None'=None, accepts: 'Iterable[ReadoutScalarVariantInput] | None'=None, protocol: 'IDCoercible | None'=None, unit: 'str | None'=None, aggregate: 'ReadoutAggregate'=..., range: 'ReadoutRangeInput | NumberRange | None'=None, within: 'ReadoutWithin'=..., kind: 'IDCoercible | None'=None, path: 'ReadoutPathInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutRangeInput(RangeInputTrait, _DeferredModel):
    """A measure's plausible range: a value outside it is warned of, not dropped"""
    min: float | None = None
    max: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutScalarVariantInput(_DeferredModel):
    """One scalar variant a SCALAR column accepts: its key, and optionally only one origin, person or app"""
    key: str = Field(description="The scalars' key: `ais_suite/n_clusters`, `org/cluster_count`")
    origin: Origin | None = Field(default=None, description='Only COMPUTED or only JUDGED scalars')
    creator: ID | None = Field(default=None, description='Only scalars this user recorded')
    app: str | None = Field(default=None, description='Only scalars recorded through this app (its identifier)')

    @_signature_only
    def __init__(self, *, key: 'str', origin: 'Origin | None'=None, creator: 'IDCoercible | None'=None, app: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
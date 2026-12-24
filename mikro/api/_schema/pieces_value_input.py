from collections.abc import Iterable
from kanne.scalars import GenericQuantity, GenericQuantityCoercible
from mikro.scalars import PlainValue, axis_value
from pydantic import AliasChoices, BaseModel, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _signature_only
from .enums import KnownBy
from .slice_input import SliceInput

class ConstantValueInput(BaseModel):
    """The fields CONSTANT reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['CONSTANT'] = Field(default='CONSTANT')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    quantity: GenericQuantity | None = Field(default=None, description="(CONSTANT) With its unit, e.g. '37 degC'")
    number: float | None = Field(default=None, description='(CONSTANT) A number that has no unit')
    text: str | None = Field(default=None, description='(CONSTANT) A name')
    flag: bool | None = Field(default=None, description='(CONSTANT) Yes or no')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CONSTANT']"='CONSTANT', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, quantity: 'GenericQuantityCoercible | None'=None, number: 'float | None'=None, text: 'str | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LinearValueInput(BaseModel):
    """The fields LINEAR reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LINEAR'] = Field(default='LINEAR')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    axis: str = Field(description='(LINEAR) The axis it runs along')
    start: GenericQuantity = Field(description="(LINEAR) At the first position, e.g. '5 mW'")
    stop: GenericQuantity | None = Field(default=None, description='(LINEAR) At the last position. This or `step`')
    step: GenericQuantity | None = Field(default=None, description='(LINEAR) From one position to the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LINEAR']"='LINEAR', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, axis: 'str', start: 'GenericQuantityCoercible', stop: 'GenericQuantityCoercible | None'=None, step: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListValueInput(BaseModel):
    """The fields LIST reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LIST'] = Field(default='LIST')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    axes: tuple[str, ...] = Field(description='(LIST) The axes it lists, the last one running fastest')
    numbers: tuple[float | None, ...] | None = Field(default=None, description='(LIST) One number per position; null where nobody knows')
    unit: str | None = Field(default=None, description='(LIST, LOOKUP) The unit of the numbers')
    texts: tuple[str | None, ...] | None = Field(default=None, description='(LIST) One name per position')
    flags: tuple[bool | None, ...] | None = Field(default=None, description='(LIST) One yes or no per position')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LIST']"='LIST', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, axes: 'Iterable[str]', numbers: 'Iterable[float | None] | None'=None, unit: 'str | None'=None, texts: 'Iterable[str | None] | None'=None, flags: 'Iterable[bool | None] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LookupValueInput(BaseModel):
    """The fields LOOKUP reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LOOKUP'] = Field(default='LOOKUP')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    dataset: ID = Field(description="(LOOKUP) The array dataset holding it. It follows that dataset's axes, which this one has under the same names and sizes; it cannot be deleted while it is used")
    unit: str | None = Field(default=None, description='(LIST, LOOKUP) The unit of the numbers')
    low: float = Field(description='(LOOKUP) The lowest number in it')
    high: float = Field(description='(LOOKUP) The highest number in it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LOOKUP']"='LOOKUP', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, dataset: 'IDCoercible', unit: 'str | None'=None, low: 'float', high: 'float') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PiecesValueInput(BaseModel):
    """The fields PIECES reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['PIECES'] = Field(default='PIECES')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    pieces: tuple['PieceInput', ...] = Field(description='(PIECES) The parts, none overlapping another. Between them, nobody knows')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PIECES']"='PIECES', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, pieces: 'Iterable[PieceInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SumValueInput(BaseModel):
    """The fields SUM reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['SUM'] = Field(default='SUM')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    reason: str | None = Field(default=None, description='Why it is known like that. What is INFERRED or ASSUMED has one: what it was worked out from, or where it was taken from')
    values: tuple['AxisValueInput', ...] = Field(description='(SUM) What is added: two or more, no two along the same axis, of any kind but SUM and LOOKUP. What one axis adds depending on another is one LIST over both')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SUM']"='SUM', known_by: 'KnownBy | None'=None, reason: 'str | None'=None, values: 'Iterable[AxisValueInput | PlainValue]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
AxisValueInput = Annotated[ConstantValueInput | LinearValueInput | ListValueInput | LookupValueInput | PiecesValueInput | SumValueInput, Field(discriminator='kind'), BeforeValidator(axis_value)]

class PieceInput(BaseModel):
    """One part of the dataset, and what a setting was there"""
    where: tuple['SliceInput', ...] = Field(description="Which of the dataset's positions, along each axis it names. `stop` is excluded")
    value: AxisValueInput = Field(description='What it was there: any kind but PIECES. A LINEAR or a LIST counts through the part')

    @_signature_only
    def __init__(self, *, where: 'Iterable[SliceInput]', value: 'AxisValueInput | PlainValue') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
PieceInput.model_rebuild()
PiecesValueInput.model_rebuild()
SumValueInput.model_rebuild()
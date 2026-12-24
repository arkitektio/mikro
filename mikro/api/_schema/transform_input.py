from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _signature_only
from .enums import PartKind

class AffineTransformInput(BaseModel):
    """The fields an AFFINE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['AFFINE'] = Field(default='AFFINE')
    affine: tuple[tuple[float, ...], ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AFFINE']"='AFFINE', affine: 'Iterable[Iterable[float]]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ByDimensionTransformInput(BaseModel):
    """The fields a BY_DIMENSION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['BY_DIMENSION'] = Field(default='BY_DIMENSION')
    parts: tuple['DimensionPartInput', ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BY_DIMENSION']"='BY_DIMENSION', parts: 'Iterable[DimensionPartInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentityTransformInput(BaseModel):
    """The fields an IDENTITY member of TransformInput reads -- only the discriminator, the map having no parameters. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['IDENTITY'] = Field(default='IDENTITY')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class MapAxisTransformInput(BaseModel):
    """The fields a MAP_AXIS member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['MAP_AXIS'] = Field(default='MAP_AXIS')
    input_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('input_axes', 'inputAxes'), serialization_alias='inputAxes')
    output_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('output_axes', 'outputAxes'), serialization_alias='outputAxes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MAP_AXIS']"='MAP_AXIS', input_axes: 'Iterable[str]', output_axes: 'Iterable[str]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RotationTransformInput(BaseModel):
    """The fields a ROTATION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['ROTATION'] = Field(default='ROTATION')
    affine: tuple[tuple[float, ...], ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ROTATION']"='ROTATION', affine: 'Iterable[Iterable[float]]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScaleTransformInput(BaseModel):
    """The fields a SCALE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['SCALE'] = Field(default='SCALE')
    scale: tuple[float, ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCALE']"='SCALE', scale: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TranslationTransformInput(BaseModel):
    """The fields a TRANSLATION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['TRANSLATION'] = Field(default='TRANSLATION')
    translation: tuple[float, ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TRANSLATION']"='TRANSLATION', translation: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnmappableTransformInput(BaseModel):
    """The fields an UNMAPPABLE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['UNMAPPABLE'] = Field(default='UNMAPPABLE')
    reason: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class DimensionPartInput(BaseModel):
    """One part of a BY_DIMENSION: its own input axes onto its own output axes, by one kind. Each kind reads only its own field beside the axes -- `scale`, `translation`, `affine` or `field` -- and refuses any other"""
    kind: PartKind
    input_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('input_axes', 'inputAxes'), serialization_alias='inputAxes')
    output_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('output_axes', 'outputAxes'), serialization_alias='outputAxes')
    scale: tuple[float, ...] | None = None
    translation: tuple[float, ...] | None = None
    affine: tuple[tuple[float, ...], ...] | None = None
    field: 'FieldInput | None' = None
    constant: tuple[int, ...] | None = None

    @_signature_only
    def __init__(self, *, kind: 'PartKind', input_axes: 'Iterable[str]', output_axes: 'Iterable[str]', scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None, affine: 'Iterable[Iterable[float]] | None'=None, field: 'FieldInput | None'=None, constant: 'Iterable[int] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FieldInput(BaseModel):
    """The array a FIELD part reads: a times array, a warp field, a label mask whose pixels are the ids of a table's rows. The array is read at a fractional position by linear interpolation of its sample centres, so a pyramid level's fractional index is still a position"""
    system: ID
    unit: str | None = None
    min: float | None = None
    max: float | None = None

    @_signature_only
    def __init__(self, *, system: 'IDCoercible', unit: 'str | None'=None, min: 'float | None'=None, max: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
TransformInput = Annotated[AffineTransformInput | ByDimensionTransformInput | IdentityTransformInput | MapAxisTransformInput | RotationTransformInput | ScaleTransformInput | TranslationTransformInput | UnmappableTransformInput, Field(discriminator='kind')]
ByDimensionTransformInput.model_rebuild()
DimensionPartInput.model_rebuild()
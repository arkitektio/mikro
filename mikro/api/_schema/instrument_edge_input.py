from collections.abc import Iterable
from kanne.scalars import Length, LengthCoercible
from mikro.scalars import RoleCoercible
from mikro.traits import LightEdgeInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .enums import LightRole, PathVia

class ElectronEdgeInput(_DeferredModel):
    """The fields ELECTRON reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['ELECTRON'] = Field(default='ELECTRON')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRON']"='ELECTRON', source: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FieldEdgeInput(_DeferredModel):
    """The fields FIELD reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['FIELD'] = Field(default='FIELD')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FIELD']"='FIELD', source: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IonEdgeInput(_DeferredModel):
    """The fields ION reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['ION'] = Field(default='ION')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ION']"='ION', source: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightEdgeInput(LightEdgeInputTrait, _DeferredModel):
    """The fields LIGHT reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['LIGHT'] = Field(default='LIGHT')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')
    roles: tuple[LightRole, ...] | None = Field(default=None, description='(LIGHT) What this light is for; several where beams share the way')
    photons: int | None = Field(default=None, description='(LIGHT) How many photons the sample absorbs at once: 2 for two-photon')
    via: PathVia | None = Field(default=None, description='(LIGHT) How it left the source')
    distance: Length | None = Field(default=None, description='(LIGHT) How far')
    focused: bool | None = Field(default=None, description='(LIGHT) As far as focusing put it: an objective and its sample. Instead of a distance')
    medium: str | None = Field(default=None, description="(LIGHT) What it went through: 'air', 'oil'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LIGHT']"='LIGHT', source: 'IDCoercible', target: 'IDCoercible', roles: 'Iterable[LightRole] | None | RoleCoercible'=None, photons: 'int | None'=None, via: 'PathVia | None'=None, distance: 'LengthCoercible | None'=None, focused: 'bool | None'=None, medium: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RadioEdgeInput(_DeferredModel):
    """The fields RADIO reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['RADIO'] = Field(default='RADIO')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RADIO']"='RADIO', source: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WireEdgeInput(_DeferredModel):
    """The fields WIRE reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['WIRE'] = Field(default='WIRE')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')
    source_port: str | None = Field(validation_alias=AliasChoices('source_port', 'sourcePort'), serialization_alias='sourcePort', default=None, description="(WIRE) The output it leaves, e.g. 'trigger out'")
    target_port: str | None = Field(validation_alias=AliasChoices('target_port', 'targetPort'), serialization_alias='targetPort', default=None, description="(WIRE) The input it enters, e.g. 'AI0' or 'channel 1'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WIRE']"='WIRE', source: 'IDCoercible', target: 'IDCoercible', source_port: 'str | None'=None, target_port: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class XrayEdgeInput(_DeferredModel):
    """The fields XRAY reads. Published for codegen; the wire type is the flat InstrumentEdgeInput"""
    kind: Literal['XRAY'] = Field(default='XRAY')
    source: ID = Field(description='Where it comes from')
    target: ID = Field(description='Where it goes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['XRAY']"='XRAY', source: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
InstrumentEdgeInput = Annotated[ElectronEdgeInput | FieldEdgeInput | IonEdgeInput | LightEdgeInput | RadioEdgeInput | WireEdgeInput | XrayEdgeInput, Field(discriminator='kind')]
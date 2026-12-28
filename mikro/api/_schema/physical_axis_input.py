from kanne.scalars import Unit, UnitCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import AxisType

class PhysicalAxisInput(_DeferredModel):
    """Input type for one axis of a unit-carrying coordinate system: its name, its semantic kind and its physical unit"""
    name: str
    type: AxisType
    unit: Unit | None = None
    metric_group: str | None = Field(validation_alias=AliasChoices('metric_group', 'metricGroup'), serialization_alias='metricGroup', default=None)
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None

    @_signature_only
    def __init__(self, *, name: 'str', type: 'AxisType', unit: 'UnitCoercible | None'=None, metric_group: 'str | None'=None, long_name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from mikro.traits import AxisInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel
from .enums import AxisType

class AxisInput(AxisInputTrait, _DeferredModel):
    """Input type for one structural axis of a dataset's pixel grid: its name and its semantic kind. Units and spacings do not belong here -- they belong to a physical space, a separate coordinate system plus one edge"""
    name: str
    type: AxisType
    metric_group: str | None = Field(validation_alias=AliasChoices('metric_group', 'metricGroup'), serialization_alias='metricGroup', default=None)
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
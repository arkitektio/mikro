from pydantic import ConfigDict, Field
from typing import Any
from .base import _DeferredModel
from .enums import DescriptorOperator

class DescriptorConstraintInput(_DeferredModel):
    """One constraint on an object's descriptors, in the shape a rekuest port states its `requires` in -- so a picker hands a port's constraints on unchanged. `key` is one of the keys the structure declares (e.g. `@mikro/n_space_axes`); a key it does not declare is refused."""
    key: str = Field(description='The descriptor key, e.g. `@mikro/n_space_axes`')
    operator: DescriptorOperator = Field(description="How the object's value is compared with `value`. MATCHES is equality, as EQUALS is")
    value: Any | None = Field(default=None, description='The value compared against: a number for GTE and LTE, a list for IN and NOT_IN, true or false for EXISTS, the member looked for with CONTAINS')
    model_config = ConfigDict(frozen=True, extra='forbid')
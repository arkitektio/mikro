from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Parameter
from .enums import ParameterType

class ParameterChoices(_DeferredModel):
    """One choice of a CHOICE: its value is what is stored, its label what is shown"""
    typename: Literal['Choice'] = Field(alias='__typename', default='Choice', exclude=True)
    value: str
    label: str | None = Field(default=None)
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class Parameter(MikroFetchable, _DeferredModel):
    """A declared value: a protocol's or role's parameter, a kind's attribute"""
    typename: Literal['Parameter'] = Field(alias='__typename', default='Parameter', exclude=True)
    key: str
    type: ParameterType
    unit: str | None = Field(default=None)
    choices: tuple[ParameterChoices, ...] | None = Field(default=None)
    "A CHOICE's choices, in order"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Parameter
        name = 'Parameter'
        type = 'Parameter'
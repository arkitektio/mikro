from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Literal

class TransformationRegion(BaseModel):
    """The boundary an edge holds inside"""
    typename: Literal['EdgeRegion'] = Field(alias='__typename', default='EdgeRegion', exclude=True)
    annotation: ID | None = Field(default=None)
    'The area annotation bounding the edge'
    mask: ID | None = Field(default=None)
    'The label mask bounding the edge'
    label: int | None = Field(default=None)
    'With `mask`: the label whose pixels the edge holds on'
    model_config = ConfigDict(frozen=True)
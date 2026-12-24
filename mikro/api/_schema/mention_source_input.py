from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class MentionSourceInput(_DeferredModel):
    """What a mention points from: exactly one (`label` goes with `segmentation`)"""
    anchor: ID | None = Field(default=None, description='A coordinate anchor: a dataset, or a position in it')
    annotation: ID | None = Field(default=None, description='A shape')
    segmentation: ID | None = Field(default=None, description="The anchor carrying a mask's Segmentation spoke")
    label: int | None = Field(default=None, description='The mask value (positive)')
    scalar: ID | None = Field(default=None, description='A scalar dataset')

    @_signature_only
    def __init__(self, *, anchor: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, segmentation: 'IDCoercible | None'=None, label: 'int | None'=None, scalar: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
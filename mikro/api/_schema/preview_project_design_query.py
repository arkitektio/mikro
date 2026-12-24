from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .design_project_input import DesignProjectInput

class PreviewProjectDesignQueryPreviewProjectDesignSlots(_DeferredModel):
    """A slot as the design would fill it"""
    typename: Literal['SlotPreview'] = Field(alias='__typename', default='SlotPreview', exclude=True)
    key: str
    count: int
    included: int
    'How many its rule brings in'
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQueryPreviewProjectDesignGroups(_DeferredModel):
    """A group as the recorded events would fill it"""
    typename: Literal['GroupPreview'] = Field(alias='__typename', default='GroupPreview', exclude=True)
    key: str
    count: int
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQueryPreviewProjectDesign(_DeferredModel):
    """What a design would do, worked out and thrown away: nothing is saved"""
    typename: Literal['ProjectDesignPreview'] = Field(alias='__typename', default='ProjectDesignPreview', exclude=True)
    slots: tuple[PreviewProjectDesignQueryPreviewProjectDesignSlots, ...]
    groups: tuple[PreviewProjectDesignQueryPreviewProjectDesignGroups, ...]
    unassigned: int
    conflicts: int
    error: str | None = Field(default=None)
    'Why it would be refused, if it would'
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQuery(_DeferredModel):
    """No documentation found for this operation."""
    preview_project_design: PreviewProjectDesignQueryPreviewProjectDesign = Field(alias='previewProjectDesign')
    'What a project design would do: how full each slot, how big each group, how many subjects unassigned or in conflict, or why it would be refused. Worked out and rolled back; nothing is saved'

    class Arguments(_DeferredModel):
        input: DesignProjectInput

    class Meta:
        document = 'query PreviewProjectDesign($input: DesignProjectInput!) {\n  previewProjectDesign(input: $input) {\n    slots {\n      key\n      count\n      included\n      __typename\n    }\n    groups {\n      key\n      count\n      __typename\n    }\n    unassigned\n    conflicts\n    error\n    __typename\n  }\n}'
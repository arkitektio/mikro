from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Part
from .part import Part

class MergePartsMutation(_DeferredModel):
    """No documentation found for this operation."""
    merge_parts: Part = Field(alias='mergeParts')
    'Merge parts found to be one piece of hardware: they become aliases of one, and every lookup follows. Keys, instruments and refs stay'

    class Arguments(_DeferredModel):
        into: ID
        parts: list[ID]

    class Meta:
        document = '\n\n'.join((_fragment_Part, 'mutation MergeParts($into: ID!, $parts: [ID!]!) {\n  mergeParts(input: { into: $into, parts: $parts }) {\n    ...Part\n    __typename\n  }\n}'))
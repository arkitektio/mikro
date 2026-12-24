from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Part
from .part import Part

class UnmergePartMutation(_DeferredModel):
    """No documentation found for this operation."""
    unmerge_part: Part = Field(alias='unmergePart')
    'Take a part out of the one it was merged into: it stands for itself again'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Part, 'mutation UnmergePart($id: ID!) {\n  unmergePart(input: { id: $id }) {\n    ...Part\n    __typename\n  }\n}'))
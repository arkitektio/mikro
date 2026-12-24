from pydantic import Field
from .base import _DeferredModel
from .collaboration import Collaboration
from .documents import _fragment_Collaboration
from .offset_pagination_input import OffsetPaginationInput

class ListCollaborationsQuery(_DeferredModel):
    """No documentation found for this operation."""
    collaborations: tuple[Collaboration, ...]
    "List the organization's collaborations: what a guest granted one sees of it (a guest: the collaborations granted to them)"

    class Arguments(_DeferredModel):
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Collaboration, 'query ListCollaborations($pagination: OffsetPaginationInput) {\n  collaborations(pagination: $pagination) {\n    ...Collaboration\n    __typename\n  }\n}'))
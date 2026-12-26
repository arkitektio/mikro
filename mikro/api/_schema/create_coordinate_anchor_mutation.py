from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .anchor_state import AnchorState
from .base import _DeferredModel, _signature_only
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_AnchorState

class CreateCoordinateAnchorInput(_DeferredModel):
    """Attach metadata spokes to an array, table or sparse dataset after ingest. Exactly one of `dataset`, `table` and `sparse` names the container; `anchor` carries the coordinates and the spokes. Get-or-create on (container, coordinates): a second call at the same coordinates adds its spokes to the one anchor, and a spoke stated twice is replaced"""
    dataset: ID | None = None
    table: ID | None = None
    sparse: ID | None = None
    anchor: CoordinateAnchorInput

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table: 'IDCoercible | None'=None, sparse: 'IDCoercible | None'=None, anchor: 'CoordinateAnchorInput') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCoordinateAnchorMutation(_DeferredModel):
    """ Attach spokes after ingest. An anchor already at these coordinates is reused, and a
 spoke stated again replaces the earlier one."""
    create_coordinate_anchor: AnchorState = Field(alias='createCoordinateAnchor')
    'Say what values are, of an array, table or sparse dataset after ingest: a label, a meaning, a value histogram, pinned to some of its coordinates. Get-or-create on (container, coordinates): a second call at the same coordinates adds its spokes to the one anchor, and a spoke stated twice is replaced'

    class Arguments(_DeferredModel):
        input: CreateCoordinateAnchorInput

    class Meta:
        document = '\n\n'.join((_fragment_AnchorState, 'mutation CreateCoordinateAnchor($input: CreateCoordinateAnchorInput!) {\n  createCoordinateAnchor(input: $input) {\n    ...AnchorState\n    __typename\n  }\n}'))
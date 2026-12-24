from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .anchor_state import AnchorState
from .base import _DeferredModel, _signature_only
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_AnchorState, _fragment_CtState, _fragment_DeviceState, _fragment_ElementConfig, _fragment_ElementState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrPulseTrain, _fragment_MrState, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RigState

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
    'Attach metadata spokes to an array, table or sparse dataset after ingest: a microscope, rig, MRI or CT scanner or electron microscope state, OME or acquisition metadata, a value histogram, a channel label or a light path, pinned to some of its coordinates. Get-or-create on (container, coordinates): a second call at the same coordinates adds its spokes to the one anchor, and a spoke stated twice is replaced'

    class Arguments(_DeferredModel):
        input: CreateCoordinateAnchorInput

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_DeviceState, _fragment_ElementState, _fragment_MrPulseTrain, _fragment_PathPiece, _fragment_CtState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrState, _fragment_RigState, _fragment_AnchorState, 'mutation CreateCoordinateAnchor($input: CreateCoordinateAnchorInput!) {\n  createCoordinateAnchor(input: $input) {\n    ...AnchorState\n    __typename\n  }\n}'))
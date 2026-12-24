from pydantic import Field
from rath.scalars import ID
from .coordinate_system import CoordinateSystem
from .enums import FrameRelation, PlacementValidity, TransformKind
from .transformation_base import TransformationBase
from .transformation_region import TransformationRegion
from .transformation_selector import TransformationSelector

class TransformationCatch(TransformationBase):
    """Catch all class for TransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)
    'A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters'
    id: ID
    kind: TransformKind
    name: str | None = Field(default=None)
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    frame_relation: FrameRelation | None = Field(default=None, alias='frameRelation')
    "Who this edge keeps, from the owners of its two ends (a specimen at a time, a setup, an atlas): WITHIN one owner, MOUNTING, NORMALIZING, CROSSWALK, or ACROSS two specimens. An end with no owner (a grid, a lens) sits in the other's frame, so placements and derivations are WITHIN. Null for a key. Stored: set on save and when an end's owner changes"
    validity: PlacementValidity
    "How much this map is actually known: VALIDATED for a map the server derived (or one someone checked), INFERRED for numbers read from metadata, MANUAL for an authored registration, UNKNOWN for one its author marked as a guess. A layer's validity is the weakest edge on its path to world"
    selector: TransformationSelector | None = Field(default=None)
    'Where along one axis this edge applies, or null for an edge that holds everywhere -- which is almost every edge. A per-channel correction is scoped to {axis: "c", index: 2}; several such edges over one axis are one piecewise map. A path query crosses a scoped edge only when it fixes that coordinate with `at`'
    region: TransformationRegion | None = Field(default=None)
    'Where in the input system this edge holds, or null when it is not bounded by a region: an area annotation, or one label of a mask. A path query crosses a bounded edge only when it stands inside with `within`'
    input: CoordinateSystem
    'The system this edge maps from'
    output: CoordinateSystem
    'The system this edge maps to'
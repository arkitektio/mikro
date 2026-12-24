from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .array_lens import ArrayLens
from .base import _signature_only
from .documents import _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore
from .slice_input import SliceInput
from .window_input import WindowInput

class CreateLensInput(BaseModel):
    """Input for the lens making a selection over an array dataset -- or within one of its lenses -- by slices"""
    dataset: ID | None = Field(default=None, description='The array dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="An array lens to cut from, in place of `dataset`: a crop of a crop. The slices are stated in this lens' own index space and composed through it; the result is the dataset's lens for the voxels that keeps")
    slices: tuple['SliceInput', ...] | None = Field(default=None, description="Slices selecting a window of the dataset (or of the lens), one per axis to restrict. Omit, or pass an empty list, for everything: the dataset's whole lens, or the lens cut from. The same selection, however spelled, is the same lens")
    box: 'LensBoxInput | None' = Field(default=None, description='In place of `slices`: a box in any coordinate system the dataset reaches, cut to the voxels whose cells it meets. With `dataset` only: a box names its own frame, it is not relative to a crop')
    annotation: ID | None = Field(default=None, description='In place of `slices`: an annotation, cut to the voxels under its stored box (crop to the ROI). With `dataset`, of the whole dataset; with `lens`, what that lens selects under the box. The cut is recorded: the annotation lists the lens as one of its `derivedLenses`')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, slices: 'Iterable[SliceInput] | None'=None, box: 'LensBoxInput | None'=None, annotation: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensBoxInput(BaseModel):
    """A box in any coordinate system an array dataset reaches -- micrometres in a physical space, a sibling dataset's grid through a shared world -- as the selection of a lens: the voxels whose cells the box meets, once the box is composed into the dataset's pixel grid"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', description="The coordinate system the windows are stated in. The dataset's pixel grid must reach it affinely, walking the transformation edges either way")
    windows: tuple['WindowInput', ...] = Field(description="The box, one window per axis it bounds. A side left open runs to the array's edge, an axis of the grid the box says nothing about is kept whole, and a window may be a plane (min equal to max)")

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', windows: 'Iterable[WindowInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLensMutation(BaseModel):
    """ Every create here is get-or-create: a lens is one row per container and normalized
 selection, so asking for the same selection twice answers with the same id."""
    create_lens: ArrayLens = Field(alias='createLens')
    "The array lens making a selection over a dataset by slices: the one that exists for that selection, or a new one with its coordinate system and its edge back into the dataset's grid"

    class Arguments(BaseModel):
        input: CreateLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore, _fragment_ArrayLens, 'mutation CreateLens($input: CreateLensInput!) {\n  createLens(input: $input) {\n    ...ArrayLens\n    __typename\n  }\n}'))
CreateLensInput.model_rebuild()
LensBoxInput.model_rebuild()
from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
from .enums import LensKind

class SetPositionLabelInput(_DeferredModel):
    """Input for naming the positions a lens pins -- the way a lens is named"""
    lens: ID = Field(description='The lens whose pinned positions to name')
    label: str | None = Field(default=None, description='What to call them, or null (or blank) to remove the name')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPositionLabelMutationSetPositionLabelBase(_DeferredModel):
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    label: str
    'What to call this lens in a list on one line, never empty: its `title`, its `origin` when the title is not already it, and its `detail` (`GFP · cells.zarr · y[0:32]`); a whole lens is called by its container. The title comes first because a row is cut at its end. A reader that lays the parts out itself asks for them instead'
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    model_config = ConfigDict(frozen=True)

class SetPositionLabelMutationSetPositionLabelBaseAnnotationLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseArrayLens(SetPositionLabelMutationSetPositionLabelBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseFixtureLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseMeshLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseNetworkLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseSparseLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseTableLens(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseCatchAll(SetPositionLabelMutationSetPositionLabelBase, _DeferredModel):
    """Catch all class for SetPositionLabelMutationSetPositionLabelBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SetPositionLabelMutation(_DeferredModel):
    """ A lens has no name of its own: this names the positions it pins (a channel, a frame), and
 every lens pinning them -- its crops, the sub-lens a scene draws the channel through -- is
 called by it. Null or blank removes the name, and what ingest recorded names them again."""
    set_position_label: Annotated[SetPositionLabelMutationSetPositionLabelBaseAnnotationLens | SetPositionLabelMutationSetPositionLabelBaseArrayLens | SetPositionLabelMutationSetPositionLabelBaseFixtureLens | SetPositionLabelMutationSetPositionLabelBaseMeshLens | SetPositionLabelMutationSetPositionLabelBaseNetworkLens | SetPositionLabelMutationSetPositionLabelBaseSparseLens | SetPositionLabelMutationSetPositionLabelBaseTableLens, Field(discriminator='typename')] | SetPositionLabelMutationSetPositionLabelBaseCatchAll = Field(alias='setPositionLabel')
    'Name the positions a lens pins (a channel, a frame), or remove the name: how a lens is named. The name sits at the coordinate anchor of those positions, beside what ingest recorded there, and every lens pinning them -- this one, its crops, the sub-lens a scene draws the channel through -- is called by it (`Lens.name`). A crop is named by the annotation it was cut to, a container by its own name'

    class Arguments(_DeferredModel):
        input: SetPositionLabelInput

    class Meta:
        document = 'mutation SetPositionLabel($input: SetPositionLabelInput!) {\n  setPositionLabel(input: $input) {\n    id\n    name\n    label\n    kind\n    __typename\n  }\n}'
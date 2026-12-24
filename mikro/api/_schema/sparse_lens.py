from mikro.traits import MikroFetchable, SparseDatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_SparseLens, _fragment_Window
from .enums import LensKind, SparseDatasetSpec
from .window import Window

class SparseLensSparseDataset(SparseDatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SparseLens(MikroFetchable, _DeferredModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    sparse_dataset: SparseLensSparseDataset = Field(alias='sparseDataset')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    spec: tuple[SparseDatasetSpec, ...]
    "What this selection structurally is: its matrix's `spec` vocabulary, read over what its windows leave free. Materialized when the lens is made, and what the `sparseSpec` filter reads. An axis a window pins to one position (min == max) no longer counts, so one feature of a MATRIX is a VECTOR -- and a SLICE when it pins exactly the axes the matrix identifies itself by and a layout makes the read contiguous, which is what a SPARSE colour or filter picker entry accepts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_SparseLens))
        name = 'SparseLens'
        type = 'SparseLens'
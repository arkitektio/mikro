from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_SparseStore

class SparseStoreLayouts(_DeferredModel):
    """One stored layout of a sparse matrix: an anndata-spelled group under `layouts/<encoding>`, holding `data`, `indices` and `indptr`. Read it with two requests -- `indptr[i:i+2]` at the position, then the range those two offsets name in `indices` and `data`."""
    typename: Literal['SparseLayout'] = Field(alias='__typename', default='SparseLayout', exclude=True)
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. A reader opens the group at this path, not the store root"
    encoding: str
    'The anndata encoding this layout declares: `csr_matrix` or `csc_matrix`. It names which axis `indptr` indexes, which is the whole of what the two layouts differ in'
    encoding_version: str | None = Field(default=None, alias='encodingVersion')
    'The version of that encoding, as the layout declares it'
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the store's `shape` this layout makes contiguous. Ask along an axis no layout compresses and there is no range to read at all, only a scan of everything"
    index_order: tuple[int, ...] = Field(alias='indexOrder')
    'The axes this layout did not compress, in the order `indices` was raveled over them. At rank two it has one member and says nothing; above it, unravel a returned position through this -- it is the one fact in the format that cannot be recovered from the bytes, so a wrong reading does not fail, it reads a different cell'
    nnz: int
    'How many nonzeros this layout holds. Read from the length of `data`, never declared'
    dtype: str
    'The dtype of the stored values'
    chunks: Any | None = Field(default=None)
    'The chunk length of each of `data`, `indices` and `indptr`. What decides the read cost: a chunk is the granularity at which bytes can be fetched, so a slice costs whole chunks -- measured on a 16 um matrix, one slice costs 0.95 ms at 32 768-element chunks and 23.55 ms at 4 Mi ones. Sized for one object-store request, where the cost is round trips rather than bytes and a chunk is also the unit the next lookup along an adjacent slice reuses'
    range_readable: bool = Field(alias='rangeReadable')
    'Whether a slice can be fetched as an exact byte range instead of as whole chunks -- true when every array is one uncompressed chunk, so `indptr` names byte offsets into the raw buffer. False is the ordinary case and not a defect: the default trades bytes for cache reuse, which is the better trade when the cost is requests'
    model_config = ConfigDict(frozen=True)

class SparseStore(MikroFetchable, _DeferredModel):
    """A sparse matrix stored as an anndata-spelled zarr group behind the S3 datalayer: `data`, `indices` and `indptr`, with the encoding, shape and chunking read from the group itself rather than declared. Its `encoding` says which axis `indptr` indexes, and so which question it answers in one contiguous read -- ask the other and there is no range to read at all."""
    __identifier__: ClassVar[Literal['@mikro/sparsestore']] = '@mikro/sparsestore'
    typename: Literal['SparseStore'] = Field(alias='__typename', default='SparseStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    spec: str | None = Field(default=None)
    'The version of the `sporadik` block this store was accepted under. A spec selects how every byte in the prefix is read, so an unknown one is refused rather than guessed at'
    shape: tuple[int, ...] | None = Field(default=None)
    'The shape of the matrix, as the root block declares it and every layout agrees. Two axes'
    layouts: tuple[SparseStoreLayouts, ...]
    "The stored layouts, one per `layouts/<encoding>` child. Which axis a layout's `indptr` indexes decides which question it answers in one contiguous read, so a store holding one layout offers one capability and a store holding both offers both. Empty while the store is unpopulated, which is the only state in which what it holds is unknown"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_SparseStore
        name = 'SparseStore'
        type = 'SparseStore'
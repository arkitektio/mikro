"""Helpers for reading and writing Mikro S3 objects via obstore."""

import asyncio
import contextlib
import datetime
import math
import os
import threading
from collections.abc import Callable, Sequence
from contextvars import ContextVar
from io import BytesIO
from typing import TYPE_CHECKING, Any, Protocol

import numpy as np
import obstore
import zarr
from obstore.store import ObjectStore as ObstoreObjectStore
from obstore.store import S3Store
from zarr.storage import ObjectStore as ZarrObjectStore
from zarr.storage import StorePath

from mikro.io.chunking import ChunkLayout, chunk_layout, roles_for
from mikro.io.scheduling import dask_scheduler
from mikro.scalars import is_dask_array

if TYPE_CHECKING:
    from obstore.store import ClientConfig, RetryConfig, S3Credential
    from pyarrow import Table  # type: ignore
    from zarr.core.buffer import Buffer

    from mikro.datalayer import DataLayer


class S3UploadGrantLike(Protocol):
    """Protocol for grants that carry S3 credentials and object coordinates."""

    @property
    def access_key(self) -> str: ...  # noqa: D102

    @property
    def secret_key(self) -> str: ...  # noqa: D102

    @property
    def session_token(self) -> str: ...  # noqa: D102

    @property
    def bucket(self) -> str: ...  # noqa: D102

    @property
    def key(self) -> str: ...  # noqa: D102


#: How to get fresh credentials for the store an upload is writing, set by the upload
#: middleware around exactly one write (:meth:`mikro.middleware.upload.UploadMiddleware`).
#: Called with the store id; returns a new grant for the *same* key. A context variable rather
#: than a parameter because the store is built several calls down, in every writer the
#: middleware drives, and the refresher is the middleware's to know about.
upload_refresher: ContextVar["Callable[[str], S3UploadGrantLike] | None"] = ContextVar(
    "upload_refresher", default=None
)

#: How long before a grant runs out a fresh one is asked for. obstore asks its credential
#: provider again shortly before the expiry it reported; refreshing a little earlier than that
#: keeps a request in flight from crossing the boundary.
UPLOAD_REFRESH_MARGIN_SECONDS = 300


class RefreshingUploadCredentials:
    """An obstore credential provider for one upload: its grant, renewed before it expires.

    A write that outlives its grant used to die partway through with a 403, and the only way
    out was a new store and a lost upload. obstore calls this whenever it needs credentials, so
    it hands back the grant it was made with until that is close to expiring and then asks the
    server for a fresh session against the same key -- the write carries on where it was.

    Thread-safe: obstore may ask from several of its workers at once, and two concurrent
    refreshes would mint two sessions for nothing.
    """

    def __init__(
        self, grant: "S3UploadGrantLike", refresh: "Callable[[], S3UploadGrantLike]"
    ) -> None:
        """Wrap the grant an upload started with, and how to renew it."""
        self._refresh = refresh
        self._lock = threading.Lock()
        self._install(grant)

    def _install(self, grant: "S3UploadGrantLike") -> None:
        self._grant = grant
        expires_in = getattr(grant, "expires_in", None)
        self._expires_at = (
            datetime.datetime.now(datetime.UTC) + datetime.timedelta(seconds=expires_in)
            if expires_in
            else None
        )

    def __call__(self) -> "S3Credential":
        """The credentials to sign the next request with."""
        with self._lock:
            if self._expires_at is not None:
                remaining = (
                    self._expires_at - datetime.datetime.now(datetime.UTC)
                ).total_seconds()
                if remaining < UPLOAD_REFRESH_MARGIN_SECONDS:
                    self._install(self._refresh())
            return {
                "access_key_id": self._grant.access_key,
                "secret_access_key": self._grant.secret_key,
                "token": self._grant.session_token or None,
                "expires_at": self._expires_at,
            }


#: Sent with every write, so the object store verifies each object as it arrives, and the
#: server reads its digest back instead of the bytes (``arkitekt_datalayer.digest``).
UPLOAD_CHECKSUM = "SHA256"


def part_size_for(size: int) -> int:
    """The part size mikro's digest of a ``size``-byte object is cut at (``arkitekt_datalayer.digest``).

    8 MiB, doubled until the parts fit S3's 10,000. An object no larger goes up in one request.
    """
    part = 8 * 1024 * 1024
    while size > part * 10_000:
        part *= 2
    return part


class ChecksummedObjectStore(ZarrObjectStore):
    """zarr's obstore adapter, writing each object in :func:`part_size_for` parts.

    zarr's own ``set`` takes obstore's default of 5 MiB parts, whose checksum is not the
    object's digest. With these, a shard up to 8 MiB is one request and the checksum the
    store verified is its digest.
    """

    async def set(self, key: str, value: "Buffer") -> None:
        self._check_writable()
        buf = value.as_buffer_like()
        await obstore.put_async(
            self.store, key, buf, chunk_size=part_size_for(memoryview(buf).nbytes)
        )

    async def set_if_not_exists(self, key: str, value: "Buffer") -> None:
        self._check_writable()
        buf = value.as_buffer_like()
        with contextlib.suppress(obstore.exceptions.AlreadyExistsError):
            await obstore.put_async(
                self.store,
                key,
                buf,
                mode="create",
                chunk_size=part_size_for(memoryview(buf).nbytes),
            )


def create_s3_store(
    endpoint_url: str,
    grant: "S3UploadGrantLike",
    client_options: "ClientConfig | None" = None,
    retry_config: "RetryConfig | None" = None,
    prefix: str | None = None,
    *,
    proxy: str | None = None,
    certificates: list[str] | None = None,
    checksum_algorithm: str | None = None,
) -> S3Store:
    """Create an obstore S3 client from a Mikro grant and endpoint.

    ``checksum_algorithm`` (:data:`UPLOAD_CHECKSUM`) sends that checksum with every request
    and part, so the object store verifies the upload as it arrives; with
    :func:`part_size_for` parts the checksum it records is the object's digest.

    ``prefix`` roots the store inside the bucket, so every key the caller passes is
    relative to it. Zarr needs this (see :func:`create_zarr_store_path`); the
    single-object paths address their key directly and leave it unset.

    ``proxy`` is the HTTP forward proxy the datalayer is only reachable through
    (see :attr:`DataLayer.proxy`). It is merged into the client options, never
    replacing them -- dropping ``allow_http`` would break every ``http://`` store.

    ``certificates`` are a pinned store's hub certificates (:attr:`DataLayer.certificates`):
    the store trusts them and nothing else, as ``Alias.ssl_context()`` does for aiohttp.
    Not through ``SSL_CERT_FILE``: obstore >= 0.11 verifies with the platform's verifier,
    which on macOS and Windows asks the OS trust store and never reads that variable.
    With the system roots disabled, reqwest checks against these roots alone with rustls's
    own verifier, so the OS's rules for server certificates (macOS: at most 825 days) do
    not apply to the hub's long-lived certificate either.
    """
    normalized_client_options: dict[str, object] = dict(client_options or {})
    if endpoint_url.startswith("http://"):
        normalized_client_options.setdefault("allow_http", True)
    if proxy:
        normalized_client_options["proxy_url"] = proxy
    if certificates:
        normalized_client_options["root_certificate"] = "\n".join(
            pem.strip() for pem in certificates
        )
        normalized_client_options["disable_system_certificates"] = True

    store_kwargs: dict[str, object] = {
        "endpoint": endpoint_url,
        "virtual_hosted_style_request": False,
        "client_options": normalized_client_options or None,
        "retry_config": retry_config,
    }
    refresh = upload_refresher.get()
    store_id = getattr(grant, "store", None)
    if refresh is not None and store_id:
        # Inside an upload: credentials that renew themselves against the same store.
        store_kwargs["credential_provider"] = RefreshingUploadCredentials(
            grant, lambda: refresh(store_id)
        )
    else:
        store_kwargs["access_key_id"] = grant.access_key
        store_kwargs["secret_access_key"] = grant.secret_key
        if grant.session_token:
            store_kwargs["session_token"] = grant.session_token
    if prefix:
        store_kwargs["prefix"] = prefix
    if checksum_algorithm:
        store_kwargs["checksum_algorithm"] = checksum_algorithm

    return S3Store(
        grant.bucket,
        **store_kwargs,
    )


def create_zarr_store_path(
    endpoint_url: str,
    grant: "S3UploadGrantLike",
    *,
    proxy: str | None = None,
    certificates: list[str] | None = None,
) -> StorePath:
    """Create a Zarr store path rooted at the granted S3 prefix.

    The store is rooted at ``grant.key`` and the node sits at the store's root, rather
    than the store being rooted at the bucket with the node at ``grant.key``. The two
    write identical objects, but only this one stays inside the grant: zarr's
    ``init_array`` walks a node's parents to create intermediate groups, and the parent
    of ``grant.key`` in a bucket-rooted store is the *bucket root* -- so that shape
    reads and writes ``<bucket>/zarr.json``, which a prefix-scoped STS grant denies with
    a 403. A node at the root has no parents to walk.
    """
    zarr_store = ChecksummedObjectStore(
        create_s3_store(
            endpoint_url,
            grant,
            prefix=grant.key,
            proxy=proxy,
            certificates=certificates,
            checksum_algorithm=UPLOAD_CHECKSUM,
        )
    )
    return StorePath(zarr_store, "")


async def acreate_s3_store(
    grant: "S3UploadGrantLike",
    datalayer: "DataLayer",
    client_options: "ClientConfig | None" = None,
    retry_config: "RetryConfig | None" = None,
) -> S3Store:
    """Create an obstore S3 client asynchronously using the active datalayer."""
    endpoint_url = await datalayer.get_endpoint_url()

    return create_s3_store(
        endpoint_url,
        grant,
        client_options=client_options,
        retry_config=retry_config,
        proxy=datalayer.proxy,
        certificates=datalayer.certificates,
    )


#: How many uncompressed bytes of shards may be in flight at once. A shard is built whole in
#: memory -- the block, its encoded chunks, and the combined object -- so the thread count,
#: not the array, is what bounds a write.
WRITE_BUFFER_BYTES = 1024**3


def _write_workers(layout: ChunkLayout, itemsize: int) -> int:
    """Threads to store with, so in-flight shards stay inside :data:`WRITE_BUFFER_BYTES`."""
    block_bytes = itemsize * math.prod(layout.shards or layout.chunks)
    return max(1, min(os.cpu_count() or 1, WRITE_BUFFER_BYTES // (3 * block_bytes)))


def write_array_to_zarr(
    store_path: StorePath,
    data: Any,  # noqa: ANN401
    dims: Sequence[str],
    *,
    layout: ChunkLayout | None = None,
) -> None:
    """Write a numpy or dask array to a zarr v3 array synchronously, its dimensions named ``dims``.

    Without a ``layout`` the array is chunked by the bare-name convention of its dimensions
    (see :func:`mikro.io.chunking.roles_for`); a dataset declaration knows the axis types and
    the rest of the pyramid, and passes the layout it chose. The default codecs are kept
    deliberately: zarr's stock sharded layout (sole top-level ``sharding_indexed``, declared
    crc32c index codecs) is exactly what the platform's readers require.

    Dask-backed arrays are streamed via ``dask.array.store`` so the full array is
    never materialised in memory; numpy arrays are written directly.
    """
    dims = [str(dim) for dim in dims]
    if len(dims) != data.ndim:
        raise ValueError(
            f"{len(dims)} dimension names {dims} for an array of shape {tuple(data.shape)}."
        )
    if layout is None:
        layout = chunk_layout(data.shape, roles_for(dims), data.dtype.itemsize)
    elif len(layout.chunks) != data.ndim:
        raise ValueError(
            f"layout chunks {layout.chunks} do not have the array's {data.ndim} dimensions {dims}."
        )
    zarr_array = zarr.create_array(
        store_path,
        shape=data.shape,
        chunks=layout.chunks,
        shards=layout.shards,
        dtype=data.dtype,
        dimension_names=dims,
        zarr_format=3,
        overwrite=True,
    )
    if is_dask_array(data):
        from dask.array.core import store as dask_store

        # Align dask blocks to the *storage object* grid — the shard when sharding,
        # else the chunk — so concurrent, lock-free writes never target the same
        # object from two blocks. A sub-shard write is a read-modify-write of the
        # whole shard, so two blocks in one shard would silently drop inner chunks.
        dask_store(
            data.rechunk(layout.shards or layout.chunks),
            zarr_array,
            lock=False,
            # The shared pool, capped at the shard budget: dask's own "threads" scheduler
            # would keep a pool per calling thread and per worker count, forever.
            scheduler=dask_scheduler(_write_workers(layout, data.dtype.itemsize)),
        )
    else:
        zarr_array[...] = np.asarray(data)


async def awrite_array_to_zarr(
    store_path: StorePath,
    data: Any,  # noqa: ANN401
    dims: Sequence[str],
    *,
    layout: ChunkLayout | None = None,
) -> None:
    """Write a numpy or dask array to a zarr v3 array without blocking the event loop.

    Delegates to the synchronous streaming writer in a worker thread so that
    dask-backed arrays are streamed to zarr chunk-by-chunk (via ``dask.array.store``)
    and are never fully materialised in memory. ``dask.array.store`` runs the dask
    scheduler synchronously, so it must not be awaited directly on the event loop.
    """
    await asyncio.to_thread(write_array_to_zarr, store_path, data, dims, layout=layout)


def get_bytes(store: ObstoreObjectStore, path: str) -> bytes:
    """Read an object fully into memory."""
    return bytes(obstore.get(store, path).bytes())


async def aget_bytes(store: ObstoreObjectStore, path: str) -> bytes:
    """Read an object fully into memory asynchronously."""
    return bytes((await obstore.get_async(store, path)).bytes())


class ParquetDatasetViaObstore:
    """Minimal parquet dataset adapter backed by obstore."""

    def __init__(self, store: ObstoreObjectStore, path: str) -> None:
        """Bind a parquet object path to a concrete obstore-backed S3 client."""
        self.store = store
        self.path = path

    def read_pandas(self) -> "Table":
        """Read the parquet object into a pyarrow table."""
        import pyarrow.parquet as pq  # type: ignore

        return pq.read_table(BytesIO(get_bytes(self.store, self.path)))

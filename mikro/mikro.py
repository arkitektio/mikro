from __future__ import annotations

from collections.abc import AsyncGenerator, Generator, Iterable
from pathlib import Path
from typing import TYPE_CHECKING, Annotated, Any, ClassVar, Self, overload

from arkitekt_spec.declare.client import client
from arkitekt_spec.declare.tested import tested_against
from arkitekt_spec.declare.wiring import Alias, Require, TokenLoader
from koil import unkoil_gen
from koil.composition import Composition
from pydantic import Field
from rath.origin import origin_context
from rath.task import TASK_HEADER, TaskLike, current_task, token_of
from rath.turms.funcs import TOperation

from mikro.api.schema import UNSET, MikroApi, MikroReaderApi, UnsetType
from mikro.datalayer import DataLayer
from mikro.io.xarray import Scales
from mikro.rath import MikroRath
from mikro.scalars import ArrayCoercible, AxisName, DerivationKey
from mikro.sourced import SourcedArray

if TYPE_CHECKING:
    from mikro.api.schema import (
        ArrayDataset,
        AxisInput,
        CoordinateAnchorInput,
        DataArrayFilter,
        DerivedFromInput,
        ScaleInput,
    )

TESTED = tested_against("mikro")
"""The mikro server this release wants: the one its release job tested it against."""

_API = Path(__file__).parent / "api"
MIKRO = Require(
    "live.arkitekt.mikro",
    "Where the user's images and their metadata live",
    version=TESTED,
)
S3 = Require("live.arkitekt.s3", "Where the user's files are stored")


_mikro_client = client(
    schema=_API / "schema.graphql",
    turms=_API / "project.json",
    # The server this release is written against: what a hub made for an app's
    # tests runs. Moves with the server's major, not with this package's.
    image="jhnnsrs/mikro:17",
)


@_mikro_client
class MikroReader(Composition, MikroReaderApi):
    """The part of mikro that only reads: an app using it asks for ``mikro_read`` alone.

    ``App(clients=[MikroReader])``, or an action that takes ``mikro: MikroReader``.
    Every operation that reads is a method of it, mixed in from the generated
    ``MikroReaderApi``, and what it fetches can be read (``.data``, ``.lens()``,
    ``.download()``). What writes needs a :class:`Mikro`.

    An action whose signature names a mikro structure still uses :class:`Mikro`,
    which is what expands it.

    Each operation is handed to ``execute``/``aexecute`` (queries and mutations) or
    ``subscribe``/``asubscribe`` (subscriptions), implemented here over the rath.
    Nothing is looked up. The objects a call returns remember this client, so
    what they fetch later goes through it too.

    Middleware:
        Serialized variables pass through the rath's ``middlewares`` chain
        before they reach the link chain. The sync path (``execute``/``subscribe``)
        calls ``process_variables``, which uses sync I/O (e.g. obstore for S3
        uploads); the async path (``aexecute``/``asubscribe``) calls
        ``aprocess_variables``.

    A run builds it with :meth:`from_fakts`.
    """

    datalayer: DataLayer = Field(
        ..., description="The datalayer for interacting with the mikro api"
    )
    rath: MikroRath

    @classmethod
    def from_fakts(
        cls,
        mikro: Annotated[Alias, MIKRO],
        s3: Annotated[Alias, S3],
        tokens: TokenLoader,
    ) -> Self:
        """Mikro: the user's images, files and metadata."""
        from mikro.connect import mikro_rath

        datalayer = DataLayer.from_alias(s3)
        return cls(rath=mikro_rath(mikro, datalayer, tokens), datalayer=datalayer)

    def scales(
        self,
        dataset: Any = None,  # noqa: ANN401 -- an ID or a dataset
        *,
        level: int | None = None,
        filters: DataArrayFilter | None = None,
    ) -> Scales:
        """Pyramid levels matching the filters, fetched on first use; each has ``.to_xarray()``."""
        from mikro.io.xarray import scales

        return scales(self, dataset, level=level, filters=filters)

    # --- executing the generated operations

    def _origin(self) -> dict[str, Any]:
        """What the objects of a result should remember: the client that fetched them.

        The origin names the client, so an object's later calls (``.data``,
        ``.download()``, a follow-up query) go through the exact client, rath and
        datalayer, that produced it.
        """
        return origin_context(client=self, rath=self.rath, datalayer=self.datalayer)

    def _headers(self, task: TaskLike | None = None) -> dict[str, Any] | None:
        """The per-call headers: the provenance token of the task this call is for.

        ``task`` when the caller named one, else whichever task is running. There
        is no per-task copy of this client: one instance serves every task, and
        what a request is attributed to is decided per call.
        """
        token = token_of(task)
        return {TASK_HEADER: token} if token else None

    @staticmethod
    def _serialize(
        operation: type[TOperation], variables: dict[str, Any]
    ) -> dict[str, Any]:
        # pydantic validation + alias resolution; exclude_unset lets the server apply
        # its own defaults for what the caller never set.
        return operation.Arguments(**variables).model_dump(
            by_alias=True, exclude_unset=True
        )

    def _apply_middlewares(
        self, variables: dict[str, Any], operation: type[TOperation]
    ) -> dict[str, Any]:
        """Runs the rath's middleware chain over the serialized variables (sync path).

        Each middleware processes the variables in order through its sync
        ``process_variables``. This happens *after* pydantic serialization
        (model_dump) but *before* the operation is sent to rath.
        """
        for middleware in self.rath.middlewares:
            variables = middleware.process_variables(variables, operation, self.rath)
        return variables

    async def _aapply_middlewares(
        self, variables: dict[str, Any], operation: type[TOperation]
    ) -> dict[str, Any]:
        """Runs the rath's middleware chain over the serialized variables (async path).

        Each middleware processes the variables in order through its async
        ``aprocess_variables``.
        """
        for middleware in self.rath.middlewares:
            variables = await middleware.aprocess_variables(
                variables, operation, self.rath
            )
        return variables

    def execute(
        self,
        operation: type[TOperation],
        variables: dict[str, Any],
        task: TaskLike | None = None,
    ) -> TOperation:
        """Executes a query or mutation in a blocking way.

        Uses the sync middleware path (process_variables) which runs
        uploads via obstore in the calling thread.
        """
        serialized = self._apply_middlewares(
            self._serialize(operation, variables), operation
        )
        x = self.rath.query(
            operation.Meta.document, serialized, headers=self._headers(task)
        )
        return operation.model_validate(x.data, context=self._origin())

    async def aexecute(
        self,
        operation: type[TOperation],
        variables: dict[str, Any],
        task: TaskLike | None = None,
    ) -> TOperation:
        """Executes a query or mutation in a non-blocking way.

        Uses the async middleware path (aprocess_variables) which runs
        uploads via obstore.
        """
        serialized = await self._aapply_middlewares(
            self._serialize(operation, variables), operation
        )
        x = await self.rath.aquery(
            operation.Meta.document, serialized, headers=self._headers(task)
        )
        return operation.model_validate(x.data, context=self._origin())

    def subscribe(
        self,
        operation: type[TOperation],
        variables: dict[str, Any],
        task: TaskLike | None = None,
    ) -> Generator[TOperation, None, None]:
        """Subscribes to an operation in a blocking way."""
        # Resolved here, on the caller's own thread, rather than after the koil
        # hop: the ambient task is the caller's, and this does not depend on how
        # faithfully the bridge copies context.
        return unkoil_gen(
            self.asubscribe,
            operation,
            variables,
            task=task if task is not None else current_task.get(),
        )

    async def asubscribe(
        self,
        operation: type[TOperation],
        variables: dict[str, Any],
        task: TaskLike | None = None,
    ) -> AsyncGenerator[TOperation, None]:
        """Subscribes to an operation in a non-blocking way.

        Uses the async middleware path (aprocess_variables).
        """
        serialized = await self._aapply_middlewares(
            self._serialize(operation, variables), operation
        )
        async for event in self.rath.asubscribe(
            operation.Meta.document, serialized, headers=self._headers(task)
        ):
            yield operation.model_validate(event.data, context=self._origin())


@_mikro_client
class Mikro(MikroReader, MikroApi):
    """The mikro client: every operation of the API is a method of it, mixed in from the
    generated ``MikroApi``. It is a :class:`MikroReader` that also writes."""

    __scopes__: ClassVar[tuple[str, ...]] = MikroApi.__scopes__
    """All of them: inherited, the reader's would win."""

    # A `SourcedArray` states its axes and where it came from, so neither has to be given.

    @overload
    def create_derived_array_dataset(
        self,
        data: SourcedArray,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName] | None = None,
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset: ...
    @overload
    def create_derived_array_dataset(
        self,
        data: ArrayCoercible,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName],
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset: ...
    def create_derived_array_dataset(
        self,
        data: ArrayCoercible,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName] | None = None,
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset:
        """Create a dataset computed from other data; see `MikroApi.create_derived_array_dataset`.

        A `SourcedArray` brings its axes and its source: ``data=mip, key="mip"`` is
        enough. What is passed wins, and with `judged_from` no source is added.
        """
        if isinstance(data, SourcedArray):
            if axes is None:
                axes = data.axes()
            if derived_from is UNSET and judged_from is UNSET:
                derived_from = [data.derive(mikro=self)]
        if axes is None:
            raise TypeError("axes= is needed: only a SourcedArray brings its own")
        return super().create_derived_array_dataset(
            data=data,
            key=key,
            axes=axes,
            derived_from=derived_from,
            judged_from=judged_from,
            scales=scales,
            anchors=anchors,
            task=task,
        )

    @overload
    async def acreate_derived_array_dataset(
        self,
        data: SourcedArray,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName] | None = None,
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset: ...
    @overload
    async def acreate_derived_array_dataset(
        self,
        data: ArrayCoercible,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName],
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset: ...
    async def acreate_derived_array_dataset(
        self,
        data: ArrayCoercible,
        key: DerivationKey,
        axes: Iterable[AxisInput | AxisName] | None = None,
        derived_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        judged_from: Iterable[DerivedFromInput] | None | UnsetType = UNSET,
        scales: Iterable[ScaleInput] | UnsetType = UNSET,
        anchors: Iterable[CoordinateAnchorInput] | None | UnsetType = UNSET,
        task: TaskLike | None = None,
    ) -> ArrayDataset:
        """Create a dataset computed from other data; see `MikroApi.acreate_derived_array_dataset`.

        A `SourcedArray` brings its axes and its source: ``data=mip, key="mip"`` is
        enough. What is passed wins, and with `judged_from` no source is added.
        """
        if isinstance(data, SourcedArray):
            if axes is None:
                axes = data.axes()
            if derived_from is UNSET and judged_from is UNSET:
                derived_from = [await data.aderive(self)]
        if axes is None:
            raise TypeError("axes= is needed: only a SourcedArray brings its own")
        return await super().acreate_derived_array_dataset(
            data=data,
            key=key,
            axes=axes,
            derived_from=derived_from,
            judged_from=judged_from,
            scales=scales,
            anchors=anchors,
            task=task,
        )

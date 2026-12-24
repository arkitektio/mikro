"""What an instrument was doing when one position of a dataset was recorded.

What ``dataset.state_at(c=0, z=5)`` hands back. The server works it out of the recording;
this gives it names: ``here["488 nm"]["power"]``.
"""

from __future__ import annotations

import operator
import re
from collections.abc import Callable, Iterable, Iterator, Mapping
from dataclasses import dataclass, field, replace
from datetime import datetime
from typing import TYPE_CHECKING, TypeAlias

from kanne.scalars import Duration, GenericQuantity, PintQuantity
from rath.turms.utils import get_attributes_or_error

if TYPE_CHECKING:
    from mikro.api.schema import (
        CoordinateInput,
        GetStateAtQueryArrayDataset,
        GetTableStateAtQueryTableDataset,
        HeldRelation,
        HoldRole,
        Imaging,
        LightPath,
        ReadoutAt,
        RecordedWith,
        SettingAt,
    )
    from mikro.mikro import MikroReader
    from mikro.traits import DatasetTrait, TableDatasetLensTrait

StateValue: TypeAlias = GenericQuantity | float | str | bool
"""What a setting was: a quantity with its unit, a number, a name, or yes or no."""

_WHILE_IT_READ = frozenset({"AROUND", "TOGETHER"})

#: What nobody set or measured is shown with why it was taken to be so.
_GUESSED = frozenset({"ASSUMED", "INFERRED"})

#: How a hold that was not around the read stands to it, in words.
_WHEN = {
    "TOGETHER": "at the same time",
    "PARALLEL": "alongside",
    "BEFORE": "before",
    "AFTER": "after",
    "UNKNOWN": "nobody said when",
}


class NotRecorded(KeyError):
    """Nobody said this. `.get()` answers ``None`` instead."""

    def __str__(self) -> str:
        """The message as it is: a `KeyError` shows it in quotes."""
        return str(self.args[0])


def _plain(name: str) -> str:
    """A name without its spelling: `flip_angle`, `flipAngle` and `Flip angle` are one."""
    return re.sub(r"[\W_]+", "", name).lower()


def _listed(names: Iterable[str]) -> str:
    return ", ".join(repr(name) for name in names) or "nothing"


def _spelled(value: object) -> str:
    return f"{value.quantity:~P}" if isinstance(value, PintQuantity) else str(value)


def _known(setting: SettingAt) -> StateValue | None:
    values = (setting.quantity, setting.number, setting.text, setting.flag)
    return next((value for value in values if value is not None), None)


def _value(setting: SettingAt, called: str) -> StateValue:
    """What a setting was, or why there is no one answer."""
    if setting.needs:
        axes = " and ".join(setting.needs)
        raise ValueError(f"{called} changes along {axes}: say which {axes}")
    if (at := setting.lookup) is not None:
        where = ", ".join(
            f"{axis}={index}" for axis, index in zip(at.axes, at.indices, strict=True)
        )
        raise ValueError(
            f"{called} is stored in the array dataset {at.dataset}: read it there, at {where}"
        )
    known = _known(setting)
    if known is None:
        raise NotRecorded(f"Nobody said what {called} was")
    return known


@dataclass(frozen=True)
class Hold:
    """One time a part was held, seen from the read."""

    part: str
    """The part's id."""
    relation: HeldRelation
    """How it stands to the read: around it, before it, after it."""
    role: HoldRole | None = None
    """What it was for, if anyone said."""
    until_read: Duration | None = None
    """From when it began to when the read did."""
    settings: Mapping[str, SettingAt] = field(default_factory=dict)
    """What the hardware did, as the server answers it."""
    stated: Mapping[str, SettingAt] = field(default_factory=dict)
    """What the machine says that came to, as the server answers it."""

    @property
    def while_it_read(self) -> bool:
        """It was so while the read ran."""
        return self.relation.value in _WHILE_IT_READ

    def __str__(self) -> str:
        """When it was, and what for."""
        when = _WHEN.get(self.relation.value, "around the read")
        since = self.until_read
        if since is not None and self.relation.value == "BEFORE":
            when = f"{_spelled(since)} before"
        return when if self.role is None else f"{self.role.value}, {when}"


class PartState(Mapping[str, StateValue]):
    """How one part was set for a read, and what the machine says that came to."""

    def __init__(self, name: str, holds: Iterable[Hold]) -> None:
        """Made by `State`: `holds` are this part's, the closest to the read first."""
        self.name = name
        self.holds = tuple(holds)
        """Every time it was held, the closest to the read first."""

    @property
    def stated(self) -> frozenset[str]:
        """The names that are what the machine stated, not how the part was set."""
        return frozenset(name for hold in self.holds for name in hold.stated)

    @property
    def assumed(self) -> Mapping[str, str]:
        """The names of what was only assumed, each with why. What was worked out is not here."""
        return {
            name: setting.reason or ""
            for hold in self.holds
            for own in (hold.settings, hold.stated)
            for name, setting in own.items()
            if setting.known_by is not None and setting.known_by.value == "ASSUMED"
        }

    def _said(self, name: str) -> list[tuple[Hold, SettingAt]]:
        found = [
            (hold, setting)
            for hold in self.holds
            for own in (hold.settings, hold.stated)
            for called, setting in own.items()
            if _plain(called) == _plain(name)
        ]
        # What it was while the read ran is the answer; what it was before only if that is all.
        return [one for one in found if one[0].while_it_read] or found

    def __getitem__(self, name: str) -> StateValue:
        """What a setting or a stated result was: ``here["488 nm"]["power"]``.

        While the read ran, if it was held then; else what it was just before or after.

        Raises:
            NotRecorded: Nobody said.
            ValueError: It has no one answer: it changes along an axis that was left out,
                or the part was held differently several times.
        """
        said = self._said(name)
        if not said:
            raise NotRecorded(
                f"Nobody said {name!r} of {self.name!r}. Known: {_listed(self)}"
            )
        called = f"{name!r} of {self.name!r}"
        if len(said) == 1:
            return _value(said[0][1], called)
        values = [_value(setting, called) for _, setting in said]
        if any(value != values[0] for value in values[1:]):
            were = "; ".join(
                f"{_spelled(value)} ({hold})"
                for (hold, _), value in zip(said, values, strict=True)
            )
            raise ValueError(
                f"{called} was not one thing: {were}. Pick with .during, .before, .after "
                "or .role(...), or go through .holds"
            )
        return values[0]

    def __contains__(self, name: object) -> bool:
        """Whether anyone said it."""
        return isinstance(name, str) and bool(self._said(name))

    def __iter__(self) -> Iterator[str]:
        """The names of what was set, then of what was stated."""
        return iter(
            dict.fromkeys(
                name
                for own in ("settings", "stated")
                for hold in self.holds
                for name in getattr(hold, own)
            )
        )

    def __len__(self) -> int:
        """How many names there are."""
        return len(tuple(iter(self)))

    def __repr__(self) -> str:
        """Every time it was held, one line each."""
        return "\n".join(self._lines())

    def _lines(self) -> list[str]:
        lines = []
        for hold in self.holds:
            said = [f"{name}={_shown(s)}" for name, s in hold.settings.items()]
            mark = " (stated)" if hold.part else ""
            said += [f"{name}={_shown(s)}{mark}" for name, s in hold.stated.items()]
            when = "" if str(hold) == "around the read" else f" ({hold})"
            lines.append(f"{self.name}{when}: {', '.join(said) or 'used'}")
        return lines


def _shown(setting: SettingAt) -> str:
    if setting.needs:
        return f"changes along {', '.join(setting.needs)}"
    if setting.lookup is not None:
        return f"in dataset {setting.lookup.dataset}"
    known = _known(setting)
    if known is None:
        return "unknown"
    how = setting.known_by
    if how is None or how.value not in _GUESSED:
        return _spelled(known)
    return f"{_spelled(known)} ({how.value.lower()}: {setting.reason})"


class State(Mapping[str, PartState]):
    """What an instrument was doing when one read made one position of a dataset.

    ``here["488 nm"]`` is a part, by its label or its id, and ``here["488 nm"]["power"]``
    what it was set to.
    """

    def __init__(
        self,
        at: Mapping[str, int],
        readout: ReadoutAt,
        recorded_with: RecordedWith | None,
        _keep: Callable[[Hold], bool] = lambda hold: True,
    ) -> None:
        """Made by ``dataset.state_at``."""
        self.at = dict(at)
        """The position."""
        self.readout = readout
        """The server's answer."""
        self.recorded_with = recorded_with
        """The whole instrument, whether or not a part of it was used here."""
        self._keep = _keep
        self._labels = _labels_of(recorded_with)
        self._holds = tuple(hold for hold in _holds_of(readout) if _keep(hold))

    # ---- The read ----

    @property
    def start(self) -> datetime | None:
        """When the read began. ``None`` if nobody said."""
        return self.readout.start

    @property
    def end(self) -> datetime | None:
        """When the read was over. ``None`` if nobody said."""
        return self.readout.end

    @property
    def since_start(self) -> Duration | None:
        """How long after the recording's start the read began."""
        return self.readout.after

    @property
    def duration(self) -> StateValue | None:
        """How long the read took. ``None`` if nobody said."""
        lasted = self.readout.duration
        try:
            return None if lasted is None else _value(lasted, "The read's duration")
        except NotRecorded:
            return None

    @property
    def read_by(self) -> str | None:
        """The part that made the data. ``None`` if nobody said."""
        part = self.readout.part
        return None if part is None else self._name(str(part))

    @property
    def light_path(self) -> LightPath | None:
        """What this read's light met, each part as it was set. ``None`` for other instruments."""
        return self.readout.light_path

    @property
    def imaging(self) -> tuple[Imaging, ...]:
        """What that comes to: magnification, pixel size, resolution."""
        return self.readout.imaging

    @property
    def stated(self) -> PartState:
        """Everything the machine stated, of any part or of the recording as a whole."""
        return PartState(
            "the recording",
            [replace(hold, settings={}) for hold in self._holds if hold.stated],
        )

    # ---- When ----

    def _only(self, keep: Callable[[Hold], bool]) -> State:
        return State(
            self.at,
            self.readout,
            self.recorded_with,
            lambda hold: self._keep(hold) and keep(hold),
        )

    @property
    def during(self) -> State:
        """Only what was held while the read ran."""
        return self._only(lambda hold: hold.while_it_read)

    @property
    def before(self) -> State:
        """Only what was held before the read, such as a pulse."""
        return self._only(lambda hold: hold.relation.value == "BEFORE")

    @property
    def after(self) -> State:
        """Only what was held after the read."""
        return self._only(lambda hold: hold.relation.value == "AFTER")

    def role(self, role: HoldRole | str) -> State:
        """Only what was held for one thing: ``here.role("EXCITATION")``."""
        from mikro.api.schema import HoldRole

        wanted = HoldRole(role)
        return self._only(lambda hold: hold.role == wanted)

    # ---- The parts ----

    def _name(self, part: str) -> str:
        """What a part is called: its label, or its id where that names no other part."""
        label = self._labels.get(part)
        others = {name for name in self._labels if name != part}
        others |= {self._labels[name] for name in others}
        if not label or label in others:
            return part
        return label

    def _part(self, name: str) -> str:
        """The id of the part of that name."""
        ids = {hold.part for hold in self._holds if hold.part} | set(self._labels)
        if name in ids:
            return name
        found = [part for part, label in self._labels.items() if label == name]
        found = found or [
            part
            for part in ids
            if _plain(name) in (_plain(part), _plain(self._labels.get(part) or ""))
        ]
        if len(found) > 1:
            raise ValueError(
                f"{len(found)} parts are called {name!r}: name one by its id, "
                f"{_listed(sorted(found))}"
            )
        if not found:
            raise NotRecorded(f"There is no part {name!r}. Held here: {_listed(self)}")
        return found[0]

    def __getitem__(self, name: str) -> PartState:
        """A part, by its label or its id.

        Raises:
            NotRecorded: There is no such part, or it was not used for this read.
            ValueError: Several parts have that label.
        """
        part = self._part(name)
        holds = [hold for hold in self._holds if hold.part == part]
        if not holds:
            raise NotRecorded(
                f"{name!r} was not held here, or nobody said. Held here: {_listed(self)}"
            )
        return PartState(self._name(part), holds)

    def __iter__(self) -> Iterator[str]:
        """The names of the parts that were held, the closest to the read first."""
        return iter(
            dict.fromkeys(self._name(hold.part) for hold in self._holds if hold.part)
        )

    def __len__(self) -> int:
        """How many parts were held."""
        return len(tuple(iter(self)))

    def __repr__(self) -> str:
        """The read, then every part, then what is stated of none."""
        where = ", ".join(f"{axis}={index}" for axis, index in self.at.items())
        lasted = self.readout.duration
        first = f"State at {where or 'any position'}"
        if self.read_by:
            first += f", read by {self.read_by}"
        if lasted is not None:
            first += f" for {_shown(lasted)}"
        lines = [line for part in self.values() for line in part._lines()]
        whole = PartState("stated", [hold for hold in self._holds if not hold.part])
        return "\n  ".join([first, *lines, *whole._lines()])


def _labels_of(recorded: RecordedWith | None) -> dict[str, str | None]:
    """Every part of an instrument by its id: what a person calls it."""
    if recorded is None:
        return {}
    parts: list[tuple[str, str | None]] = []
    if recorded.light_path is not None:
        for element in recorded.light_path.elements:
            inside = [slot.holds for slot in element.slots or ()]
            for piece in (element, element.holds, *inside):
                if piece is not None:
                    parts.append((str(piece.id), piece.label))
    for kit in (recorded.mr, recorded.em, recorded.ct, recorded.rig):
        if kit is not None:
            parts += [(str(part.id), part.label) for part in kit.hardware.components]
    return dict(parts)


def _holds_of(readout: ReadoutAt) -> list[Hold]:
    """What was held for a read, with what was stated of each hold beside it.

    A claim about no part is a hold of the part ``""``: only `State.stated` has it.
    """
    said: dict[tuple[int | None, str, str], dict[str, SettingAt]] = {}
    for claim in readout.stated:
        name = claim.name if claim.name else claim.kind.value.lower()
        if claim.of:
            name = f"{name} of {claim.of}"
        key = (claim.block, str(claim.part or ""), claim.relation.value)
        said.setdefault(key, {})[name] = claim.value
    relations = {claim.relation.value: claim.relation for claim in readout.stated}

    holds = [
        Hold(
            part=str(held.part),
            relation=held.relation,
            role=held.role,
            until_read=held.until_read,
            settings={setting.name: setting for setting in held.settings},
            stated=said.pop((held.block, str(held.part), held.relation.value), {}),
        )
        for held in readout.held
    ]
    # What is of no hold: of the read itself, of a whole block, or of the whole recording.
    holds += [
        Hold(part=part, relation=relations[relation], stated=stated)
        for (_, part, relation), stated in said.items()
    ]
    return holds


def _position(
    dataset: DatasetTrait | TableDatasetLensTrait, at: Mapping[str, int]
) -> dict[str, int]:
    """A position as the server takes it: whole numbers, counted from the start."""
    names = getattr(dataset, "axis_names", None)
    shape = getattr(dataset, "shape", None)
    sizes = dict(zip(names, shape, strict=True)) if names and shape else {}
    position = {}
    for axis, index in at.items():
        index = operator.index(index)
        # An axis the dataset does not have may be a loop its data does not show.
        if index < 0 and axis in sizes:
            index += sizes[axis]
        if index < 0:
            raise IndexError(f"{axis}={at[axis]} is before the first position")
        position[axis] = index
    return position


def states_at(
    client: MikroReader, dataset: DatasetTrait, at: Mapping[str, int]
) -> list[State]:
    """What the instrument was doing for every read that made one position."""
    return _states(client.get_state_at, dataset, at)


def table_states_at(
    client: MikroReader, table: TableDatasetLensTrait, at: Mapping[str, int]
) -> list[State]:
    """The same for the rows of a table."""
    return _states(client.get_table_state_at, table, at)


def _states(
    ask: Callable[
        [str, list[CoordinateInput]],
        GetStateAtQueryArrayDataset | GetTableStateAtQueryTableDataset,
    ],
    dataset: DatasetTrait | TableDatasetLensTrait,
    at: Mapping[str, int],
) -> list[State]:
    from mikro.api.schema import CoordinateInput

    position = _position(dataset, at)
    answer = ask(
        str(get_attributes_or_error(dataset, "id")),
        [CoordinateInput(name=axis, value=n) for axis, n in position.items()],
    )
    return [
        State(position, readout, answer.recorded_with)
        for readout in answer.recording_at
    ]


def the_one_of(states: list[State], at: Mapping[str, int]) -> State:
    """The state, where a position was made by one read; else which axis to add."""
    if len(states) == 1:
        return states[0]
    where = ", ".join(f"{axis}={index}" for axis, index in at.items())
    where = where or "a position with no axis given"
    if not states:
        raise NotRecorded(f"Nobody said what read {where} of this dataset")
    axes = sorted({axis for state in states for axis in state.readout.needs})
    raise ValueError(
        f"{len(states)} reads made {where}: "
        + (f"say which {' and '.join(axes)}, or " if axes else "")
        + "take them all with states_at()"
    )

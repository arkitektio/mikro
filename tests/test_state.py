"""`dataset.state_at` names what the server answered. No server: `states.json` holds its answers."""

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast

import pytest
from kanne.scalars import GenericQuantity

from mikro import MikroReader
from mikro.api.schema import (
    CoordinateInput,
    GetStateAtQuery,
    GetStateAtQueryArrayDataset,
)
from mikro.state import NotRecorded, State
from mikro.traits import DatasetTrait, TableDatasetLensTrait

ANSWERS = json.loads((Path(__file__).parent / "states.json").read_text("utf-8"))


class Dataset(DatasetTrait):
    """A dataset of one of the recordings the server answered for."""

    id = "1"

    def __init__(self, recording: str, **sizes: int) -> None:
        self.recording = recording
        self.axis_names, self.shape = tuple(sizes), tuple(sizes.values())
        self.asked: list[str] = []

    def get_state_at(
        self, id: str, at: list[CoordinateInput]
    ) -> GetStateAtQueryArrayDataset:
        key = " ".join([self.recording, *(f"{one.name}={one.value}" for one in at)])
        self.asked.append(key)
        return GetStateAtQuery.model_validate(ANSWERS[key]).array_dataset

    def here(self, **at: int) -> State:
        return self.state_at(cast("MikroReader", self), **at)


def confocal() -> Dataset:
    return Dataset("confocal", c=2, z=11, y=512, x=512)


def quantity(text: str) -> GenericQuantity:
    return GenericQuantity(text)


@pytest.fixture(autouse=True)
def the_dataset_answers(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("mikro.traits.reader_of", lambda obj, mikro=None: mikro)


def test_a_part_is_found_by_its_label_or_id_and_its_setting_by_name() -> None:
    here = confocal().here(c=0, z=5)
    assert here["488 nm"]["power"] == quantity("5 mW")
    assert here["l488"]["Power"] == quantity("5 mW")
    assert here["emission wheel"]["slot"] == "GFP"
    assert list(here) == ["488 nm", "Emission wheel", "Pinhole", "Heated stage"]
    assert here.read_by == "PMT"
    assert here.duration == quantity("1.2 us")
    path = here.light_path
    assert path is not None
    assert "l561" not in {element.id for element in path.elements}


def test_what_nobody_said_is_an_error_that_lists_what_is_known() -> None:
    here = confocal().here(c=0, z=5)
    with pytest.raises(NotRecorded, match="'gain' of '488 nm'. Known: 'power'"):
        here["488 nm"]["gain"]
    assert here["488 nm"].get("gain") is None
    assert "gain" not in here["488 nm"]
    with pytest.raises(NotRecorded, match="'561 nm' was not held here"):
        here["561 nm"]
    with pytest.raises(NotRecorded, match="no part '640 nm'. Held here: '488 nm'"):
        here["640 nm"]
    assert here.get("640 nm") is None


def test_an_axis_can_be_left_out_unless_what_is_asked_changes_along_it() -> None:
    here = confocal().here(c=0)
    assert here["Pinhole"]["diameter"] == quantity("50 um")
    with pytest.raises(ValueError, match="changes along z: say which z"):
        here["488 nm"]["power"]


def test_several_reads_are_an_error_that_names_the_axis_to_add() -> None:
    with pytest.raises(ValueError, match="2 reads made z=5: say which c"):
        confocal().here(z=5)
    dataset = confocal()
    states = dataset.states_at(cast("MikroReader", dataset), z=5)
    assert [list(state)[0] for state in states] == ["488 nm", "561 nm"]


def test_an_index_can_count_from_the_end() -> None:
    dataset = confocal()
    dataset.here(c=-2, z=-6)
    assert dataset.asked == ["confocal c=0 z=5"]
    with pytest.raises(IndexError, match="z=-12"):
        dataset.here(z=-12)


def test_no_read_is_an_error_and_no_states() -> None:
    dataset = SimpleNamespace(
        get_state_at=lambda *_, **__: SimpleNamespace(
            recording_at=(), recorded_with=None
        )
    )
    client = cast("Any", dataset)
    assert confocal().states_at(client, c=0) == []
    with pytest.raises(NotRecorded, match="Nobody said what read c=0"):
        confocal().state_at(client, c=0)


def test_what_was_stated_stands_beside_what_was_set_and_is_marked() -> None:
    here = Dataset("diffusion", t=4, z=9).here(t=1, z=0)
    gradients = here["Gradient coils"]
    assert gradients["strength"] == quantity("45 mT/m")
    assert gradients["b_value"] == quantity("1000 s/mm**2")
    assert gradients.stated == {"b_value"}
    assert here.stated["sequence"] == "ep2d_diff"
    assert here.light_path is None


def test_a_part_held_several_times_is_picked_by_role_or_time() -> None:
    here = Dataset("diffusion", t=4, z=9).here(t=1, z=0)
    with pytest.raises(ValueError, match=r"90 deg \(EXCITATION.*180 deg \(REFOCUSING"):
        here["Body coil"]["flip_angle"]
    assert here.role("EXCITATION")["Body coil"]["flip_angle"] == quantity("90 deg")
    assert not here.during.get("Body coil")

    steps = Dataset("steps", sweep=15, t=20000).here(sweep=9)
    with pytest.raises(ValueError, match=r"-10 mV \(at the same time\); -70 mV"):
        steps["Amplifier"]["voltage"]
    assert [hold.settings["voltage"].quantity for hold in steps["Amplifier"].holds] == [
        quantity("-10 mV"),
        quantity("-70 mV"),
    ]


def test_a_pulse_before_the_read_is_not_what_was_on_during_it() -> None:
    here = Dataset("palm", y=2048, x=2048).here()
    assert list(here.before) == ["405 nm"]
    assert "405 nm" not in here.during
    assert here["405 nm"]["power"] == quantity("0.05 mW")
    assert here["561 nm"]["power"] == quantity("40 mW")


def test_it_prints_every_part_with_what_was_so() -> None:
    assert str(Dataset("palm").here()).splitlines() == [
        "State at any position, read by EMCCD for 30 ms",
        "  EMCCD: gain=300.0",
        "  561 nm: power=40 mW",
        "  405 nm (6 ms before): power=0.05 mW",
        "  TIRF mirror: incidence_angle=66 deg (stated)",
    ]


def test_what_was_assumed_is_shown_with_why() -> None:
    """A guess never looks like what the instrument was told."""
    answer = json.loads(json.dumps(ANSWERS["confocal c=0 z=5"]))
    (readout,) = answer["arrayDataset"]["recordingAt"]
    held = next(one for one in readout["held"] if one["part"] == "l488")
    power = next(one for one in held["settings"] if one["name"] == "power")
    assert not confocal().here(c=0, z=5)["488 nm"].assumed

    power |= {"knownBy": "ASSUMED", "reason": "what such lasers do"}
    read = GetStateAtQuery.model_validate(answer).array_dataset
    here = State({}, read.recording_at[0], read.recorded_with)
    assert here["488 nm"].assumed == {"power": "what such lasers do"}
    assert "power=5 mW (assumed: what such lasers do)" in repr(here)

    power |= {"knownBy": "INFERRED"}
    read = GetStateAtQuery.model_validate(answer).array_dataset
    here = State({}, read.recording_at[0], read.recorded_with)
    assert not here["488 nm"].assumed
    assert "(inferred: what such lasers do)" in repr(here)


class Events(TableDatasetLensTrait):
    """A table the same instrument recorded."""

    id = "7"
    axis_names = ("t", "y", "x")


def test_a_table_answers_as_a_dataset_does() -> None:
    asked: list[tuple[str, dict[str, int]]] = []

    def answer(id: str, at: list[CoordinateInput]) -> GetStateAtQueryArrayDataset:
        asked.append((id, {one.name: one.value for one in at}))
        return confocal().get_state_at(
            id,
            [CoordinateInput(name="c", value=0), CoordinateInput(name="z", value=5)],
        )

    client = cast("Any", SimpleNamespace(get_table_state_at=answer))
    here = Events().state_at(client, y=4, x=700)
    assert asked == [("7", {"y": 4, "x": 700})]
    assert dict(here) == dict(confocal().here(c=0, z=5))
    # Nobody knows how many positions there are, so none is counted from the end.
    with pytest.raises(IndexError, match="y=-1"):
        Events().state_at(client, y=-1)

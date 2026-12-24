"""How a dataset was recorded, as the generated inputs send it and the queries read it."""

from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np
import pytest
from kanne.scalars import GenericQuantity
from pydantic import ValidationError

from mikro.api.schema import (
    BathSettingsInput,
    BlockOrder,
    CameraSettingsInput,
    ChangerSettingsInput,
    ClaimInput,
    ClaimKind,
    CoilInput,
    CoilSettingsInput,
    Combination,
    ConstantValueInput,
    GetRecordingQuery,
    GradientSettingsInput,
    HoldInput,
    HoldRole,
    KnownBy,
    LaserInput,
    LaserSettingsInput,
    LightEdgeInput,
    LightRole,
    LinearValueInput,
    LoopInput,
    NamedSettingInput,
    PieceInput,
    PiecesValueInput,
    RadioEdgeInput,
    RawAxisInput,
    ReadInput,
    ReconstructedBy,
    ReconstructionInput,
    RecordedBlockRecordedGroup,
    RecordedBlockRecordedHold,
    RecordedBlockRecordedRead,
    RecordedBlockRecordedReconstruction,
    RecordedBlockRecordedRoutine,
    RecordedInstrument,
    RecordedWithInput,
    RoutineInput,
    SampleInput,
    SliceInput,
    StageSettingsInput,
    StateRecordingInput,
    SumValueInput,
)


def test_a_recording_is_sent_as_it_is_stated() -> None:
    """Every block, setting and value brings its kind, and nothing that was not given."""
    exposure = ConstantValueInput(quantity="50 ms", known_by=KnownBy.SET)
    deeper = LinearValueInput(axis="z", start="5 mW", stop="40 mW")
    blue = HoldInput(
        settings=[LaserSettingsInput(part="blue", power=deeper)],
        duration=exposure,
        role=HoldRole.EXCITATION,
    )
    gain = CameraSettingsInput(part="camera", gain=ConstantValueInput(number=2))
    frame = ReadInput(
        part="camera", gives=["y", "x"], duration=exposure, settings=[gain]
    )
    given = StateRecordingInput(
        dataset="1",
        started_at=datetime(2026, 3, 1, 10, tzinfo=ZoneInfo("Europe/Berlin")),
        recording=LoopInput(
            over=[SliceInput(axis="z")],
            every=ConstantValueInput(quantity="1 s"),
            how=BlockOrder.TOGETHER,
            do=[blue, frame],
        ),
    )
    sent = given.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert sent["startedAt"] == "2026-03-01T10:00:00+01:00"
    root = sent["recording"]
    assert root["kind"] == "LOOP" and root["how"] == "TOGETHER"
    assert [block["kind"] for block in root["do"]] == ["HOLD", "READ"]
    (laser,) = root["do"][0]["settings"]
    assert laser["kind"] == "LASER" and laser["power"]["kind"] == "LINEAR"
    assert root["do"][1]["settings"][0]["kind"] == "CAMERA"
    assert root["do"][1]["duration"]["knownBy"] == "SET"
    assert "at" not in root["do"][1]


def test_what_a_block_and_a_value_need() -> None:
    for incomplete in (SumValueInput, PiecesValueInput, HoldInput):
        with pytest.raises(ValidationError):
            incomplete.model_validate({})
    off = ConstantValueInput(quantity="0 mW")
    where = [SliceInput(axis="c", start=0, stop=1)]
    power = PiecesValueInput(pieces=[PieceInput(where=where, value=off)])
    assert LaserSettingsInput(part="blue", power=power).power == power


def test_a_recording_is_read_whole() -> None:
    """Every level of a value has a class of its own; the innermost must keep its parts."""
    one = {"__typename": "ConstantValue", "quantity": "1 mW"}
    ramp = {"__typename": "LinearValue", "axis": "z", "start": "0 mW", "stop": "4 mW"}
    added = {"__typename": "SumValue", "knownBy": "MEASURED", "values": [one, ramp]}
    where = [{"__typename": "Slice", "axis": "c", "start": 1, "stop": 2}]
    power = {
        "__typename": "PiecesValue",
        "pieces": [{"__typename": "Piece", "where": where, "value": added}],
    }
    held = {
        "part": "blue",
        "kind": "LASER",
        "settings": [{"name": "power", "value": power}],
    }
    thickness = {"kind": "SHEET_THICKNESS", "part": "blue", "value": one}
    shared = {"where": [], "at": None}
    blocks = [
        {
            "__typename": "RecordedHold",
            "index": 0,
            "parent": None,
            "kind": "HOLD",
            "how": "UNKNOWN",
            "combined": "SUM",
            "settings": [held],
            "stated": [thickness],
            **shared,
        },
        {
            "__typename": "RecordedRead",
            "index": 1,
            "parent": 0,
            "kind": "READ",
            "part": "camera",
            "gives": ["y", "x"],
            "into": [],
            "settings": [],
            "stated": [],
            **shared,
        },
        {
            "__typename": "RecordedWait",
            "index": 2,
            "parent": 0,
            "kind": "BLOCK",
            **shared,
        },
    ]
    read = GetRecordingQuery.model_validate(
        {
            "arrayDataset": {
                "id": "1",
                "recordedWith": None,
                "recording": {"id": "1", "stated": [], "blocks": blocks},
            }
        }
    )
    recording = read.array_dataset.recording
    assert recording is not None
    hold, frame, later = recording.blocks
    assert isinstance(hold, RecordedBlockRecordedHold)
    assert hold.combined is Combination.SUM
    assert isinstance(frame, RecordedBlockRecordedRead)
    # a kind of block this client does not know yet says so, and where it is
    assert (later.typename, later.parent, later.index) == ("RecordedWait", 0, 2)
    assert frame.parent == hold.index and frame.part == "camera"
    (came_to,) = hold.stated
    assert (came_to.kind, came_to.part) == (ClaimKind.SHEET_THICKNESS, "blue")
    value = hold.settings[0].settings[0].value
    assert value.typename == "PiecesValue"
    inner = value.pieces[0].value
    assert inner.typename == "SumValue"
    assert inner.known_by is KnownBy.MEASURED
    assert [added.typename for added in inner.values] == [
        "ConstantValue",
        "LinearValue",
    ]


def test_a_time_made_of_parts_keeps_them() -> None:
    """A block's times can be null, and are read whole when they are not."""
    ramp = {"__typename": "LinearValue", "axis": "z", "start": "0 s", "step": "1 s"}
    one = {"__typename": "ConstantValue", "quantity": "2 s"}
    where = [{"__typename": "Slice", "axis": "c", "start": 1, "stop": 2}]
    piece = {"__typename": "Piece", "where": where, "value": one}
    times = {
        "ConstantValue": one,
        "LinearValue": ramp,
        "SumValue": {"__typename": "SumValue", "values": [one, ramp]},
        "PiecesValue": {"__typename": "PiecesValue", "pieces": [piece]},
    }
    for kind, at in times.items():
        read = RecordedBlockRecordedGroup.model_validate(
            {
                "index": 0,
                "parent": None,
                "kind": "BLOCK",
                "where": [],
                "at": at,
                "how": "IN_TURN",
            }
        )
        assert read.at is not None and type(read.at).__name__ == f"AxisValue{kind}"
        told = read.at.model_dump(by_alias=True, exclude_unset=True)
        assert told.keys() == at.keys() - {"__typename"}


def test_an_instrument_is_read_with_its_parts_and_what_goes_between_them() -> None:
    read = RecordedInstrument.model_validate(
        {
            "id": "1",
            "elements": [
                {
                    "id": "pipette",
                    "kind": "ELECTRODE",
                    "identifiers": [],
                    "holds": [],
                    "nominal": {"electrodeType": "PATCH_PIPETTE"},
                },
                {
                    "id": "headstage",
                    "kind": "HEADSTAGE",
                    "identifiers": [],
                    "holds": [],
                },
            ],
            "edges": [
                {
                    "source": "pipette",
                    "target": "headstage",
                    "kind": "WIRE",
                    "roles": [],
                    "focused": False,
                }
            ],
        }
    )
    pipette, _ = read.elements
    assert pipette.nominal is not None
    assert pipette.nominal.electrode_type == "PATCH_PIPETTE"
    assert [edge.kind for edge in read.edges] == ["WIRE"]


def test_an_instrument_is_sent_by_its_id_or_in_parts() -> None:
    parts = RecordedWithInput(
        elements=[LaserInput(id="blue"), CoilInput(id="head"), SampleInput(id="fish")],
        edges=[
            LightEdgeInput(source="blue", target="fish", roles=LightRole.EXCITATION),
            RadioEdgeInput(source="fish", target="head"),
        ],
    )
    sent = parts.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert [one["kind"] for one in sent["elements"]] == ["LASER", "COIL", "SAMPLE"]
    assert [one["kind"] for one in sent["edges"]] == ["LIGHT", "RADIO"]
    assert sent["edges"][0]["roles"] == ["EXCITATION"]
    stored = RecordedWithInput(instrument="12")
    assert stored.model_dump(by_alias=True, exclude_unset=True) == {"instrument": "12"}


def test_a_routine_says_what_took_part_and_what_it_found() -> None:
    found = StageSettingsInput(part="stage", z=ConstantValueInput(quantity="909.7 um"))
    routine = RoutineInput(name="Autofocus", parts=["stage"], found=[found])
    sent = routine.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert sent["kind"] == "ROUTINE" and sent["parts"] == ["stage"]
    assert sent["found"][0]["z"]["kind"] == "CONSTANT"
    assert "description" not in sent
    with pytest.raises(ValidationError):
        RoutineInput.model_validate({"name": "Autofocus"})


def test_what_ran_during_a_routine_is_told_apart_from_how_it_worked() -> None:
    frames = LoopInput(over=[SliceInput(axis="t")], do=[ReadInput(part="camera")])
    lock = RoutineInput(
        name="Focus lock",
        parts=["stage", "camera"],
        do=[frames],
        steps=[ReadInput(part="camera")],
    )
    sent = lock.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert [one["kind"] for one in sent["do"]] == ["LOOP"]
    assert [one["kind"] for one in sent["steps"]] == ["READ"]


def test_a_routine_is_read_with_what_it_found() -> None:
    height = {
        "__typename": "ConstantValue",
        "knownBy": "MEASURED",
        "quantity": "909.7 um",
        "number": None,
        "text": None,
        "flag": None,
    }
    routine = RecordedBlockRecordedRoutine.model_validate(
        {
            "__typename": "RecordedRoutine",
            "index": 1,
            "parent": 0,
            "kind": "ROUTINE",
            "where": [],
            "at": None,
            "how": "UNKNOWN",
            "name": "Autofocus",
            "parts": ["stage"],
            "steps": [],
            "description": "The sharpest of eleven won.",
            "found": [
                {
                    "part": "stage",
                    "kind": "STAGE",
                    "settings": [{"name": "z", "value": height}],
                }
            ],
            "duration": None,
        }
    )
    assert (routine.name, routine.parts) == ("Autofocus", ("stage",))
    (stage,) = routine.found
    assert (stage.part, stage.settings[0].name) == ("stage", "z")


def test_an_mr_pulse_is_a_coil_held_for_something() -> None:
    """As a laser is: with a role, and without a duration where nobody said one."""
    tipped = ConstantValueInput(quantity="9 deg")
    pulse = HoldInput(
        settings=[CoilSettingsInput(part="body")],
        stated=[ClaimInput(kind=ClaimKind.FLIP_ANGLE, part="body", value=tipped)],
        role=HoldRole.EXCITATION,
    )
    weighting = HoldInput(
        settings=[GradientSettingsInput(part="gradients")], role=HoldRole.DIFFUSION
    )
    echo = ReadInput(part="head", at=ConstantValueInput(quantity="2.98 ms"))
    lines = LoopInput(
        over=[SliceInput(axis="ky")],
        every=ConstantValueInput(quantity="2.3 s"),
        how=BlockOrder.IN_TURN,
        triggered_by="ecg",
        do=[pulse, weighting, echo],
    )
    image = ReconstructionInput(
        axes=[
            RawAxisInput(
                name="ky",
                size=96,
                becomes=["y"],
                by=ReconstructedBy.FOURIER,
                center_index=32,
            )
        ],
        method="GRAPPA",
        do=[lines],
    )
    sent = image.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert sent["kind"] == "RECONSTRUCTION"
    assert sent["axes"] == [
        {
            "name": "ky",
            "size": 96,
            "becomes": ["y"],
            "by": "FOURIER",
            "centerIndex": 32,
        }
    ]
    (looped,) = sent["do"]
    assert looped["triggeredBy"] == "ecg"
    tip, weigh, read = looped["do"]
    assert (tip["role"], weigh["role"]) == ("EXCITATION", "DIFFUSION")
    # What the coil did, and beside it what that came to.
    assert tip["settings"] == [{"kind": "COIL", "part": "body"}]
    (angle,) = tip["stated"]
    assert (angle["kind"], angle["part"]) == ("FLIP_ANGLE", "body")
    assert angle["value"]["quantity"] == "9 deg"
    assert weigh["settings"] == [{"kind": "GRADIENT", "part": "gradients"}]
    assert "duration" not in tip and read["part"] == "head"
    with pytest.raises(ValidationError, match="axes"):
        ReconstructionInput(do=[lines])  # pyright: ignore[reportCallIssue]


def test_what_was_calculated_is_read_with_its_raw_axes() -> None:
    ky = {
        "name": "ky",
        "size": None,
        "becomes": ["y"],
        "by": "FOURIER",
        "centerIndex": 32,
        "reversed": True,
        "oversampling": None,
        "acceleration": 2,
        "referenceLines": None,
        "fraction": 0.75,
    }
    made = RecordedBlockRecordedReconstruction.model_validate(
        {
            "__typename": "RecordedReconstruction",
            "index": 0,
            "parent": None,
            "kind": "RECONSTRUCTION",
            "where": [],
            "at": None,
            "how": "UNKNOWN",
            "axes": [ky],
            "method": "GRAPPA",
            "kernel": None,
            "corrections": ["DIS2D"],
        }
    )
    (axis,) = made.axes
    assert (axis.name, axis.becomes, axis.center_index) == ("ky", ("y",), 32)
    assert (made.method, made.corrections) == ("GRAPPA", ("DIS2D",))


def test_a_value_that_stayed_is_given_as_it_is() -> None:
    short = HoldInput(
        settings=[LaserSettingsInput(part="blue", power="5 mW", in_beam=True)],
        duration="100 ms",
        do=[ReadInput(part="camera", at=GenericQuantity("2 ms"))],
    )
    power = ConstantValueInput(quantity="5 mW")
    held = LaserSettingsInput(
        part="blue", power=power, in_beam=ConstantValueInput(flag=True)
    )
    long = HoldInput(
        settings=[held],
        duration=ConstantValueInput(quantity="100 ms"),
        do=[ReadInput(part="camera", at=ConstantValueInput(quantity="2 ms"))],
    )
    assert short == long
    assert short.model_dump(
        mode="json", by_alias=True, exclude_unset=True
    ) == long.model_dump(mode="json", by_alias=True, exclude_unset=True)
    assert SumValueInput(values=["5 mW"]) == SumValueInput(values=[power])


@pytest.mark.parametrize(
    ("given", "kept"),
    [
        ("-3.5 um", {"quantity": "-3.5 um"}),
        ("90 deg", {"quantity": "90 deg"}),
        ("GFP", {"text": "GFP"}),
        ("525/50", {"text": "525/50"}),
        ("40x", {"text": "40x"}),
        ("2", {"text": "2"}),
        (True, {"flag": True}),
        (np.float32(0.5), {"number": 0.5}),
        (np.int64(2), {"number": 2}),
    ],
)
def test_a_number_with_a_unit_is_a_quantity(
    given: str | float | bool, kept: dict[str, object]
) -> None:
    setting = NamedSettingInput(name="setting", value=given)
    assert setting.value == ConstantValueInput.model_validate(kept)


def test_what_a_slot_is_called_is_a_name() -> None:
    name = ConstantValueInput(text="525 nm")
    assert ChangerSettingsInput(part="wheel", slot="525 nm").slot == name
    assert LaserSettingsInput(part="laser", wavelength="525 nm").wavelength != name
    assert BathSettingsInput(part="bath", solution="10 mM").solution == (
        ConstantValueInput(text="10 mM")
    )


def test_a_list_is_no_plain_value() -> None:
    """Nobody said along which axis it runs."""
    with pytest.raises(ValidationError):
        LaserSettingsInput.model_validate({"part": "blue", "power": ["1 mW", "2 mW"]})

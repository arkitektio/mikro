"""What is true along a dataset's axes, as the generated inputs send and read it."""

from datetime import datetime
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError

from mikro.api.schema import (
    AcquiredFactInput,
    ConstantValueInput,
    GetFactsQuery,
    KnownBy,
    LabelFactInput,
    LaserFactInput,
    LinearValueInput,
    ListValueInput,
    PieceInput,
    PiecesValueInput,
    SliceInput,
    StateFactsInput,
    SumValueInput,
)


def test_facts_are_sent_as_they_are_stated() -> None:
    """Each value and fact brings its kind, and nothing that was not given."""
    slices = LinearValueInput(axis="z", start="0 ms", step="100 ms")
    channels = ListValueInput(axes=["c"], numbers=[0, 2], unit="s")
    given = StateFactsInput(
        dataset="1",
        facts=[
            LabelFactInput(value=ListValueInput(axes=["c"], texts=["DAPI", "GFP"])),
            AcquiredFactInput(
                start=datetime(2026, 3, 1, 10, tzinfo=ZoneInfo("Europe/Berlin")),
                delay=SumValueInput(values=[slices, channels]),
                lasting=ConstantValueInput(quantity="50 ms", known_by=KnownBy.SET),
            ),
        ],
    )
    label, acquired = given.model_dump(mode="json", by_alias=True, exclude_unset=True)[
        "facts"
    ]
    names = {"kind": "LIST", "axes": ["c"], "texts": ["DAPI", "GFP"]}
    assert label == {"kind": "LABEL", "value": names}
    assert acquired["start"] == "2026-03-01T10:00:00+01:00"
    assert acquired["delay"]["kind"] == "SUM"
    assert [value["kind"] for value in acquired["delay"]["values"]] == [
        "LINEAR",
        "LIST",
    ]
    assert acquired["lasting"]["knownBy"] == "SET"


def test_a_sum_and_pieces_need_their_parts() -> None:
    with pytest.raises(ValidationError):
        SumValueInput.model_validate({})
    with pytest.raises(ValidationError):
        PiecesValueInput.model_validate({})
    off = ConstantValueInput(quantity="0 mW")
    where = [SliceInput(axis="c", start=0, stop=1)]
    power = PiecesValueInput(pieces=[PieceInput(where=where, value=off)])
    assert LaserFactInput(part="blue", power=power).power == power


def test_a_sum_inside_a_piece_is_read_whole() -> None:
    """Every level of a value has a class of its own; the innermost must keep its parts."""
    one = {"__typename": "ConstantValue", "quantity": "1 mW"}
    ramp = {"__typename": "LinearValue", "axis": "z", "start": "0 mW", "stop": "4 mW"}
    added = {"__typename": "SumValue", "knownBy": "MEASURED", "values": [one, ramp]}
    where = [{"__typename": "PieceRange", "axis": "c", "start": 1, "stop": 2}]
    piece = {"__typename": "Piece", "where": where, "value": added}
    power = {"__typename": "PiecesValue", "pieces": [piece]}
    setting = {"name": "power", "dependsOn": ["c", "z"], "value": power}
    fact = {"id": "1", "kind": "LASER", "part": "blue", "settings": [setting]}
    read = GetFactsQuery.model_validate(
        {"arrayDataset": {"id": "1", "recording": None, "facts": [fact]}}
    )
    held = read.array_dataset.facts[0].settings[0].value
    assert held.typename == "PiecesValue"
    inner = held.pieces[0].value
    assert inner.typename == "SumValue"
    assert inner.known_by is KnownBy.MEASURED
    assert [value.typename for value in inner.values] == [
        "ConstantValue",
        "LinearValue",
    ]

from types import SimpleNamespace

import dask.array as da
import duckdb
import numpy as np

from mikro.api.schema import BoundSide, ColumnRole
from mikro.boxes import box, box_columns, crop, label_boxes


def _mask() -> np.ndarray:
    mask = np.zeros((4, 8, 8), dtype=np.uint16)  # (t, y, x)
    mask[1:3, 2:4, 5:7] = 3  # a cell living in frames 1 and 2
    mask[0, 0, 0] = 9
    mask[3, 7, 7] = 9  # one label, two places: one enclosing box
    return mask


def test_label_boxes_agree_across_blocks_and_carry_time() -> None:
    whole = label_boxes(_mask(), "tyx")
    chunked = label_boxes(da.from_array(_mask(), chunks=(2, 3, 3)), "tyx")
    for key in whole:
        np.testing.assert_array_equal(whole[key], chunked[key])
    assert whole["label"].tolist() == [3, 9]
    assert [whole[f"{a}_{s}"][0] for a in "tyx" for s in ("min", "max")] == [
        1,
        3,
        2,
        4,
        5,
        7,
    ]
    assert [whole[f"{a}_{s}"][1] for a in "tyx" for s in ("min", "max")] == [
        0,
        4,
        0,
        8,
        0,
        8,
    ]


def test_a_label_crops_its_dataset_to_its_box() -> None:
    boxes = label_boxes(_mask(), "tyx")
    con = duckdb.connect()
    con.register("boxes", {k: v for k, v in boxes.items()})
    columns = [
        SimpleNamespace(name=c.name, role=c.role, bounds=c.bounds)
        for c in box_columns("1", "tyx")
    ]
    table = SimpleNamespace(name="boxes", columns=columns, data=con.table("boxes"))
    assert columns[0].role == ColumnRole.COORDINATE
    assert columns[1].bounds.side == BoundSide.MIN
    assert box(table, 3) == {"t": (1, 3), "y": (2, 4), "x": (5, 7)}

    asked = {}
    dataset = SimpleNamespace(
        axis_names=("t", "y", "x"),
        shape=(4, 8, 8),
        lens=lambda mikro, **w: asked.update(w),
    )
    crop(dataset, table, 3, pad=2)
    assert asked == {"t": (0, 4), "y": (0, 6), "x": (3, 8)}

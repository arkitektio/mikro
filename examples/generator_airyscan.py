"""Image scanning (Airyscan): 32 small detectors where a confocal has one pinhole.

Each element of the array sees a sharp, dim image from a slightly shifted point of view.
Shifted back by half their offset and added up, they are sharper than an open pinhole and as
bright. The array is one DETECTOR that says how many `elements` are read as it; the raw
image keeps one frame per element.

Run:  python generator_airyscan.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    EMISSION,
    EXCITATION,
    Study,
    bandpass,
    check,
    connected,
    counted,
    filaments,
    laser,
    objective,
    stage,
)
from scipy.ndimage import fourier_gaussian, fourier_shift

from mikro.api.schema import (
    AxisType,
    ColorMap,
    DetectorInput,
    DetectorNominalInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    ScannerInput,
    SliceInput,
    ValueRelation,
)

RNG = np.random.default_rng(23)
SHAPE = (160, 200)
PIXEL_NM = 40.0
LIT_NM, SEEN_NM = 0.21 * 488 / 1.4, 0.21 * 525 / 1.4  # the two spots' sigmas
PITCH_NM = 0.2 * 1.22 * 525 / 1.4  # between two elements, seen at the sample


def elements() -> np.ndarray:
    """Where the 32 elements sit, in nm: the middle of a hexagonal grid."""
    rows, columns = np.mgrid[-4:5, -4:5]
    y = rows * np.sqrt(3) / 2 * PITCH_NM
    x = (columns + rows / 2) * PITCH_NM
    grid = np.stack([y.ravel(), x.ravel()], axis=1)
    return grid[np.argsort(np.hypot(*grid.T), kind="stable")[:32]]


def scanned(sample: np.ndarray) -> np.ndarray:
    """What each element records. Its spot is where the lit and the seen one overlap."""
    both = LIT_NM**2 + SEEN_NM**2
    spectrum = fourier_gaussian(
        np.fft.fft2(sample), LIT_NM * SEEN_NM / np.sqrt(both) / PIXEL_NM
    )
    return np.stack(
        [
            np.exp(-(at @ at) / (2 * both))
            * np.fft.ifft2(
                fourier_shift(spectrum, at * LIT_NM**2 / both / PIXEL_NM)
            ).real
            for at in elements()
        ]
    )


def reassigned(frames: np.ndarray) -> np.ndarray:
    """Every element's image moved back to where its light came from, and added."""
    share = LIT_NM**2 / (LIT_NM**2 + SEEN_NM**2)
    return np.sum(
        [
            np.fft.ifft2(fourier_shift(np.fft.fft2(frame), -at * share / PIXEL_NM)).real
            for frame, at in zip(frames, elements(), strict=True)
        ],
        axis=0,
    )


def width(image: np.ndarray) -> float:
    """A point's sigma along x, in nm."""
    x = np.arange(image.shape[1])
    line = image.sum(axis=0)
    centre = (line * x).sum() / line.sum()
    return float(np.sqrt((line * (x - centre) ** 2).sum() / line.sum())) * PIXEL_NM


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("488 nm"),
        ScannerInput(id="scanner"),
        objective(63, 1.4, "oil"),
        *stage(),
        bandpass("500 nm", "550 nm"),
        DetectorInput(
            id="array", nominal=DetectorNominalInput(elements=len(elements()))
        ),
    ],
    edges=[
        ("laser", "scanner", "objective", "sample", EXCITATION),
        ("sample", "objective", "scanner", "filter", "array", EMISSION),
    ],
)
# At each position all the elements are read at once.
RECORDING = LoopInput(
    over=[SliceInput(axis="y"), SliceInput(axis="x")],
    do=[ReadInput(part="array", gives=["element"])],
)


if __name__ == "__main__":
    point = np.zeros(SHAPE)
    point[SHAPE[0] // 2, SHAPE[1] // 2] = 1
    opened, sharper = (
        width(scanned(point).sum(axis=0)),
        width(reassigned(scanned(point))),
    )
    check(
        sharper < 0.85 * opened,
        f"a point's sigma is {sharper:.0f} nm, {opened:.0f} nm with an open pinhole",
    )
    expected = scanned(filaments(SHAPE, 25, RNG))
    recorded = xr.DataArray(
        counted(1 + 300 * expected / expected.max(), RNG), dims=("element", "y", "x")
    )
    result = xr.DataArray(
        reassigned(recorded.values.astype(float)).astype(np.float32), dims=("y", "x")
    )

    with connected() as mikro:
        study = Study(
            mikro, "Airyscan · synthetic", types={"element": AxisType.CHANNEL}
        )
        raw = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"y": PIXEL_NM / 1000, "x": PIXEL_NM / 1000},
        )
        image = study.computed(
            "reassigned",
            result,
            raw.lens().derive_projection(
                ["y", "x"], value_relation=ValueRelation.TRANSFORMED
            ),
        )
        study.show(image, result, ColorMap.GREEN)
        study.show(raw, recorded, element=0)

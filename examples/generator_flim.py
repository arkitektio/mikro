"""FLIM: when each photon arrived after the laser pulse, drawn as a phasor.

Two dyes of the same colour differ only in how long they stay excited. The image keeps an
arrival-time histogram per pixel on a MICROTIME axis. The light path states what gives that
axis its meaning: the laser's `repetitionRate`, and the counting electronics'
`timeResolution` and `deadTime`.

Run:  python generator_flim.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    EMISSION,
    EXCITATION,
    MICROMETER,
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
from scipy.ndimage import gaussian_filter

from mikro import Unit
from mikro.api.schema import (
    AxisType,
    ColorMap,
    DetectorInput,
    DetectorSettingsInput,
    HoldInput,
    LaserSettingsInput,
    LoopInput,
    PhasorColorMode,
    PhasorTransferInput,
    ReadInput,
    RecordedWithInput,
    ScannerInput,
    SliceInput,
    TransferFunctionInput,
)

RNG = np.random.default_rng(15)
SHAPE = (96, 128)
PIXEL_UM = 0.1
BINS, PERIOD_NS = 64, 12.5  # one period of an 80 MHz laser
BIN_NS = PERIOD_NS / BINS
LIFETIMES_NS = (1.0, 3.5)


def decay(lifetime: float) -> np.ndarray:
    """The chance of each arrival bin, with what is left over from earlier pulses."""
    edges = np.arange(BINS + 1) * BIN_NS
    survived = np.exp(-edges / lifetime) / (1 - np.exp(-PERIOD_NS / lifetime))
    return survived[:-1] - survived[1:]


def phase_lifetime(histogram: np.ndarray) -> np.ndarray:
    """The lifetime from the phasor's phase, at the laser's own frequency."""
    omega = 2 * np.pi / PERIOD_NS
    turn = np.exp(1j * omega * (np.arange(BINS) + 0.5) * BIN_NS)
    phasor = np.tensordot(turn, histogram, axes=1) / histogram.sum(axis=0).clip(1)
    return np.tan(np.angle(phasor)) / omega


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("485 nm", pulse_width="90 ps"),
        ScannerInput(id="scanner"),
        objective(60, 1.2, "water"),
        *stage(),
        bandpass("500 nm", "550 nm"),
        DetectorInput(id="spad"),
    ],
    edges=[
        ("laser", "scanner", "objective", "sample", EXCITATION),
        ("sample", "objective", "scanner", "filter", "spad", EMISSION),
    ],
)
# The laser's repetition rate is the clock the photons' arrival is read against.
RECORDING = HoldInput(
    settings=[LaserSettingsInput(part="laser", repetition_rate="80 MHz")],
    do=[
        LoopInput(
            over=[SliceInput(axis="y"), SliceInput(axis="x")],
            do=[
                ReadInput(
                    part="spad",
                    gives=["microtime"],
                    duration="20 us",
                    settings=[
                        DetectorSettingsInput(
                            part="spad",
                            time_resolution=f"{BIN_NS * 1000:.4f} ps",
                            dead_time="80 ns",
                        )
                    ],
                )
            ],
        )
    ],
)


if __name__ == "__main__":
    dyes = [gaussian_filter(filaments(SHAPE, 6, RNG), 1.2) for _ in LIFETIMES_NS]
    expected = sum(
        900 * decay(lifetime)[:, None, None] * dye / dye.max()
        for lifetime, dye in zip(LIFETIMES_NS, dyes, strict=True)
    )
    recorded = xr.DataArray(
        counted(np.asarray(expected), RNG), dims=("microtime", "y", "x")
    )
    found = phase_lifetime(recorded.values.astype(float))
    for lifetime, own, other in zip(LIFETIMES_NS, dyes, dyes[::-1], strict=True):
        alone = (own > 0.4 * own.max()) & (other < 0.005 * other.max())
        measured = float(np.median(found[alone]))
        check(
            abs(measured - lifetime) < 0.15 * lifetime,
            f"the {lifetime} ns dye measures {measured:.2f} ns",
        )

    with connected() as mikro:
        study = Study(
            mikro,
            "FLIM · synthetic",
            {"microtime": Unit("nanosecond"), "y": MICROMETER, "x": MICROMETER},
            {"microtime": AxisType.MICROTIME},
        )
        dataset = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"microtime": BIN_NS, "y": PIXEL_UM, "x": PIXEL_UM},
        )
        mikro.create_phasor_layer(
            lens=dataset.lens(),
            scene=study.scene,
            phasor_axis="microtime",
            harmonic=1,
            transfer=PhasorTransferInput(
                mode=PhasorColorMode.PHASE,
                min="0.5 ns",
                max="4 ns",
                colormap=ColorMap.RAINBOW,
                weight_by_intensity=True,
                intensity=TransferFunctionInput(colormap=ColorMap.GREY),
            ),
        )

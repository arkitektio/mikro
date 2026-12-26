"""Structured illumination: nine striped images, and the finer one computed from them.

Stripes mix with the sample's detail and shift what is too fine for the objective into what
it passes. Three phases at three angles are enough to separate the shifted parts and put
them back. The recording says the stripes' `angle` and `phase` for every raw frame, so the
reconstruction can be repeated from the dataset alone::

    dataset.state_at(frame=4)["Stripe pattern"]["phase"]

Run:  python generator_sim.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    EMISSION,
    EXCITATION,
    Study,
    bandpass,
    camera,
    check,
    connected,
    counted,
    filaments,
    laser,
    objective,
    radial_frequency,
    stage,
    tube_lens,
)

from mikro.api.schema import (
    AxisType,
    ClaimInput,
    ClaimKind,
    ColorMap,
    DimensionPartInput,
    HoldInput,
    ListValueInput,
    LoopInput,
    ModulatorInput,
    ModulatorSettingsInput,
    PartKind,
    PathElementSubkind,
    ReadInput,
    RecordedWithInput,
    SliceInput,
    TransformKind,
    ValueRelation,
)

RNG = np.random.default_rng(13)
SHAPE = (160, 208)
PIXEL_UM = 6.5 / 100
FINE_UM = PIXEL_UM / 2  # the reconstruction's grid
CUTOFF = 2 * 1.49 / 0.525  # what the objective passes, in cycles per um
PERIOD_UM = 0.2
FRAMES = [(angle, phase) for angle in (0, 60, 120) for phase in (0, 120, 240)]


def transfer(frequency: np.ndarray) -> np.ndarray:
    """How much of each spatial frequency an ideal objective passes."""
    r = np.clip(frequency / CUTOFF, 0, 1)
    return 2 / np.pi * (np.arccos(r) - r * np.sqrt(1 - r**2))


def grid() -> tuple[np.ndarray, np.ndarray]:
    """y and x of the fine grid, in um."""
    y, x = np.mgrid[: 2 * SHAPE[0], : 2 * SHAPE[1]]
    return y * FINE_UM, x * FINE_UM


def wave(angle: float) -> tuple[float, float]:
    """The stripes' frequency along y and x."""
    turned = np.deg2rad(angle)
    return float(np.sin(turned)) / PERIOD_UM, float(np.cos(turned)) / PERIOD_UM


def record(sample: np.ndarray) -> np.ndarray:
    """The nine raw frames."""
    y, x = grid()
    passes = transfer(radial_frequency(sample.shape, FINE_UM))
    frames = []
    for angle, phase in FRAMES:
        ky, kx = wave(angle)
        stripes = 1 + np.cos(2 * np.pi * (ky * y + kx * x) + np.deg2rad(phase))
        seen = np.fft.ifft2(np.fft.fft2(sample * stripes) * passes).real
        frames.append(seen[::2, ::2])
    return np.stack(frames)


def upsampled(frame: np.ndarray) -> np.ndarray:
    """A frame's spectrum on the fine grid; sample 0 stays where it is."""
    spectrum = np.zeros((2 * SHAPE[0], 2 * SHAPE[1]), complex)
    rows = np.fft.fftfreq(SHAPE[0], 1 / SHAPE[0]).astype(int)
    columns = np.fft.fftfreq(SHAPE[1], 1 / SHAPE[1]).astype(int)
    spectrum[np.ix_(rows, columns)] = np.fft.fft2(frame)
    return 4 * spectrum


def reconstruct(frames: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """The super-resolved image, and the widefield one deblurred the same way."""
    y, x = grid()
    fy, fx = np.fft.fftfreq(y.shape[0], FINE_UM), np.fft.fftfreq(y.shape[1], FINE_UM)
    total = np.zeros(y.shape, complex)
    weight = np.zeros(y.shape)
    for start in range(0, len(FRAMES), 3):
        angle = FRAMES[start][0]
        phases = np.deg2rad([phase for _, phase in FRAMES[start : start + 3]])
        mixing = np.stack(
            [np.ones(3), np.exp(1j * phases) / 2, np.exp(-1j * phases) / 2], axis=1
        )
        spectra = np.stack([upsampled(f) for f in frames[start : start + 3]])
        bands = np.tensordot(np.linalg.inv(mixing), spectra, axes=1)
        ky, kx = wave(angle)
        for order, band in zip((0, 1, -1), bands, strict=True):
            back = np.exp(-2j * np.pi * order * (ky * y + kx * x))
            moved = np.fft.fft2(np.fft.ifft2(band) * back)
            passed = transfer(
                np.hypot(fy[:, None] + order * ky, fx[None, :] + order * kx)
            )
            total += passed * moved
            weight += passed**2
    frequency = radial_frequency(y.shape, FINE_UM)
    reach = CUTOFF + 1 / PERIOD_UM
    taper = np.clip(1 - frequency / reach, 0, 1)
    sharp = np.fft.ifft2(total / (weight + 0.02) * taper).real
    passes = transfer(frequency)
    wide = upsampled(frames.mean(axis=0)) * passes / (passes**2 + 0.02) * taper
    return sharp, np.fft.ifft2(wide).real


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("488 nm"),
        ModulatorInput(
            id="slm", subkind=PathElementSubkind.SLM, label="Stripe pattern"
        ),
        objective(100, 1.49, immersion="oil"),
        *stage(),
        bandpass("500 nm", "550 nm"),
        tube_lens(),
        camera(),
    ],
    edges=[
        ("laser", "slm", "objective", "sample", EXCITATION),
        ("sample", "objective", "filter", "tube-lens", "camera", EMISSION),
    ],
)
RECORDING = LoopInput(
    over=[SliceInput(axis="frame")],
    do=[
        HoldInput(
            settings=[
                ModulatorSettingsInput(
                    part="slm",
                    angle=ListValueInput(
                        axes=["frame"], numbers=[a for a, _ in FRAMES], unit="deg"
                    ),
                    phase=ListValueInput(
                        axes=["frame"], numbers=[p for _, p in FRAMES], unit="deg"
                    ),
                )
            ],
            stated=[
                ClaimInput(
                    kind=ClaimKind.STRIPE_PERIOD, value=f"{PERIOD_UM * 1000:.0f} nm"
                )
            ],
            do=[ReadInput(part="camera", gives=["y", "x"])],
        )
    ],
)


def agreement(image: np.ndarray, sample: np.ndarray) -> float:
    """Correlation with the sample, only in detail too fine for the objective."""
    frequency = radial_frequency(sample.shape, FINE_UM)
    fine = (frequency > 1.05 * CUTOFF) & (frequency < 1.6 * CUTOFF)
    a, b = np.fft.fft2(image)[fine], np.fft.fft2(sample)[fine]
    return float(np.abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


if __name__ == "__main__":
    sample = filaments((2 * SHAPE[0], 2 * SHAPE[1]), 24, RNG)
    expected = record(sample)
    recorded = xr.DataArray(
        counted(50 + 6000 * expected / expected.max(), RNG), dims=("frame", "y", "x")
    )
    sharp, wide = reconstruct(recorded.values.astype(float))
    check(agreement(sharp, sample) > 0.6, "detail beyond the objective's limit is real")
    check(agreement(wide, sample) < 0.2, "and widefield does not have it")
    result = xr.DataArray(sharp.astype(np.float32), dims=("y", "x"))

    with connected() as mikro:
        study = Study(mikro, "SIM · synthetic", types={"frame": AxisType.CHANNEL})
        raw = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"y": PIXEL_UM, "x": PIXEL_UM},
        )
        finer = DimensionPartInput(
            kind=PartKind.SCALE,
            input_axes=("y", "x"),
            output_axes=("y", "x"),
            scale=(0.5, 0.5),
        )
        dataset = study.computed(
            "reconstruction",
            result,
            raw.lens().derive(
                kind=TransformKind.BY_DIMENSION,
                parts=[finer],
                value_relation=ValueRelation.TRANSFORMED,
            ),
        )
        study.show(dataset, result, ColorMap.GREEN)
        study.show(raw, recorded, frame=0)

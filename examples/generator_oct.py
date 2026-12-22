"""OCT: depth from the colours in which two beams interfere.

A broad source is split between the sample and a mirror. What comes back from a layer deeper
in the sample interferes in finer fringes across the spectrum, and a Fourier transform turns
the fringes into depth. How fine depth is resolved follows from the source's `bandwidth`
alone. The mirror's arm has the role REFERENCE, and a grating (DISPERSER) spreads the
spectrum over a line camera. The device does the transform itself, so the volume is the
acquisition.

Run:  python generator_oct.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    ILLUMINATION,
    MICROMETER,
    REFERENCE,
    SCATTER,
    Study,
    check,
    connected,
    objective,
    stage,
)
from scipy.ndimage import gaussian_filter

from mikro.api.schema import (
    DisperserNominalInput,
    LightPathEdgeInput,
    LightPathInput,
    PathBeamSplitterInput,
    PathCameraInput,
    PathDisperserInput,
    PathLampInput,
    PathMirrorInput,
    PathScannerInput,
    PathVia,
    SourceNominalInput,
    SplitterNominalInput,
)

RNG = np.random.default_rng(22)
CENTRE_UM, BANDWIDTH_UM = 0.84, 0.05
SAMPLES, DEPTHS = 1024, 128
SHAPE = (24, 96)  # y, x
STEP_UM = 10.0  # between two depth profiles
# The camera reads wavenumbers k evenly, over three bandwidths.
SPAN = 2 * np.pi * 3 * BANDWIDTH_UM / CENTRE_UM**2
K = 2 * np.pi / CENTRE_UM + np.linspace(-SPAN / 2, SPAN / 2, SAMPLES, endpoint=False)
DEPTH_UM = np.pi / SPAN  # between two samples of the transform


def profiles(reflectors: list[tuple[np.ndarray, float]], finer: int = 1) -> np.ndarray:
    """Depth profiles from the fringes of (depth in um, strength) per position."""
    sigma = 2 * np.pi * BANDWIDTH_UM / CENTRE_UM**2 / 2.355
    source = np.exp(-(((K - K.mean()) / sigma) ** 2) / 2)
    fringes = sum(
        strength * np.cos(2 * K * depth[..., None]) for depth, strength in reflectors
    )
    noise = RNG.normal(0, 1e-3, np.shape(fringes))
    spectrum = source * (np.asarray(fringes) + noise)
    return np.abs(np.fft.rfft(spectrum, SAMPLES * finer, axis=-1))


def skin() -> np.ndarray:
    """Three wavy layers over speckle, in dB, as (y, z, x)."""
    surface = 60 + gaussian_filter(RNG.normal(0, 1, SHAPE), (3, 10)) * 120
    layers = [(surface, 1.0), (surface + 70, 0.4), (surface + 180, 0.25)]
    speckle = [(surface + RNG.uniform(0, 260, SHAPE), 0.04) for _ in range(40)]
    seen = profiles([*layers, *speckle])[..., :DEPTHS]
    return 20 * np.log10(seen / seen.max() + 1e-5).transpose(0, 2, 1)


PATH = LightPathInput(
    elements=[
        PathLampInput(
            id="source",
            nominal=SourceNominalInput(
                wavelength="840 nm",
                bandwidth="50 nm",
                lamp_type="superluminescent diode",
            ),
        ),
        PathBeamSplitterInput(
            id="splitter", nominal=SplitterNominalInput(reflects=0.5)
        ),
        PathMirrorInput(id="reference-mirror"),
        PathScannerInput(id="scanner"),
        objective(5, 0.055),
        stage(),
        PathDisperserInput(
            id="grating",
            nominal=DisperserNominalInput(line_spacing="0.833 um"),
        ),
        PathCameraInput(id="line-camera"),
    ],
    edges=[
        ("source", "splitter", ILLUMINATION, REFERENCE),
        LightPathEdgeInput(
            source="splitter",
            target="scanner",
            roles=ILLUMINATION,
            via=PathVia.TRANSMITTED,
        ),
        ("scanner", "objective", "stage", ILLUMINATION),
        LightPathEdgeInput(
            source="splitter",
            target="reference-mirror",
            roles=REFERENCE,
            via=PathVia.REFLECTED,
        ),
        ("reference-mirror", "splitter", REFERENCE),
        ("stage", "objective", "scanner", "splitter", SCATTER),
        ("splitter", "grating", "line-camera", SCATTER, REFERENCE),
    ],
)


if __name__ == "__main__":
    single = profiles([(np.array(100.0), 1.0)], finer=16)
    width = float((single > single.max() / 2).sum()) * DEPTH_UM / 16
    theory = 0.44 * CENTRE_UM**2 / BANDWIDTH_UM
    check(
        abs(width / theory - 1) < 0.1,
        f"a mirror is {width:.1f} um thick, the bandwidth says {theory:.1f}",
    )
    recorded = xr.DataArray(skin().astype(np.float32), dims=("y", "z", "x"))

    with connected() as mikro:
        study = Study(mikro, "OCT · synthetic", dict.fromkeys("yzx", MICROMETER))
        dataset = study.acquired(
            recorded, PATH, scale={"y": STEP_UM, "z": DEPTH_UM, "x": STEP_UM}
        )
        study.show(dataset, recorded, projected=True)

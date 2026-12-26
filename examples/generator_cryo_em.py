"""Cryo-EM: a micrograph of frozen particles, and the electrons that made it.

The recording is written like any other, with electrons in place of light: what the source and
the camera were set to, and what the microscope states came of it, its defocus and dose. The
voltage gives the electrons' wavelength, and with the defocus where the micrograph's contrast
vanishes: the rings in its power spectrum, which the check looks for.

Run:  python generator_cryo_em.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    check,
    connected,
    counted,
    radial_frequency,
    same_parts,
    stage,
)
from scipy.ndimage import gaussian_filter

from mikro import Unit, create_space
from mikro.api.schema import (
    CameraInput,
    CameraNominalInput,
    ClaimInput,
    ClaimKind,
    ColorMap,
    ColumnPosition,
    Combination,
    CoordinateAnchorInput,
    DetectorMode,
    DetectorType,
    ElectronEdgeInput,
    ElectronLensInput,
    ElectronLensNominalInput,
    ElectronSourceInput,
    ElectronSourceNominalInput,
    ElectronSourceSettingsInput,
    EmitterType,
    HoldInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    StageSettingsInput,
)

RNG = np.random.default_rng(25)
SHAPE = (384, 512)
PIXEL_NM = 0.1
WAVELENGTH_NM = 1.9687e-3  # at 300 kV
DEFOCUS_NM, ABERRATION_NM = 1500.0, 2.7e6
DOSE = 40.0  # electrons per square angstrom

MICROSCOPE = RecordedWithInput(
    elements=[
        ElectronSourceInput(
            id="gun", nominal=ElectronSourceNominalInput(emitter=EmitterType.COLD_FIELD)
        ),
        *stage(),
        ElectronLensInput(
            id="objective",
            nominal=ElectronLensNominalInput(
                column=ColumnPosition.OBJECTIVE, spherical_aberration="2.7 mm"
            ),
        ),
        CameraInput(
            id="camera",
            nominal=CameraNominalInput(
                detector_type=DetectorType.DIRECT_ELECTRON,
                pixel_size="5 um",
                modes=[DetectorMode.COUNTING],
            ),
        ),
    ],
    edges=[
        ElectronEdgeInput(source="gun", target="sample"),
        ElectronEdgeInput(source="sample", target="objective"),
        ElectronEdgeInput(source="objective", target="camera"),
    ],
)
# Forty short frames, added up.
RECORDING = HoldInput(
    settings=[
        ElectronSourceSettingsInput(part="gun", voltage="300 kV"),
        StageSettingsInput(part="stage", temperature="80 K"),
    ],
    stated=[
        ClaimInput(kind=ClaimKind.ACQUISITION_MODE, value="TEM"),
        ClaimInput(kind=ClaimKind.MAGNIFICATION, value=130000),
        ClaimInput(kind=ClaimKind.DEFOCUS, value=f"-{DEFOCUS_NM / 1000} um"),
        ClaimInput(kind=ClaimKind.DOSE, value=f"{DOSE} e/angstrom**2"),
    ],
    do=[
        LoopInput(
            name="frame",
            times=40,
            combined=Combination.SUM,
            do=[ReadInput(part="camera", gives=["y", "x"], duration="50 ms")],
        )
    ],
)


def particles() -> np.ndarray:
    """How much each point delays the electrons, in radians."""
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]]
    delay = np.zeros(SHAPE)
    for _ in range(28):
        cy, cx = RNG.uniform(0, SHAPE[0]), RNG.uniform(0, SHAPE[1])
        delay[np.hypot(y - cy, x - cx) < 32] = 0.2
    grain = RNG.normal(0, 1, SHAPE)  # atoms scatter at every scale
    return delay * (1 + grain) + 0.05 * gaussian_filter(grain, 0.5)


def transferred(frequency: np.ndarray) -> np.ndarray:
    """How a delay at each spatial frequency (1/nm) shows in the micrograph."""
    k2 = frequency**2
    turned = np.pi * WAVELENGTH_NM * k2
    turned = turned * (DEFOCUS_NM - ABERRATION_NM * WAVELENGTH_NM**2 * k2 / 2)
    return -2 * np.sin(turned)


if __name__ == "__main__":
    frequency = radial_frequency(SHAPE, PIXEL_NM)
    contrast = np.fft.ifft2(np.fft.fft2(particles()) * transferred(frequency)).real
    recorded = xr.DataArray(
        counted(DOSE * (PIXEL_NM * 10) ** 2 * (1 + contrast), RNG), dims=("y", "x")
    )
    power = np.abs(np.fft.fft2(recorded.values - recorded.values.mean())) ** 2
    rings = np.arange(0.35, 0.85, 0.02)
    ring = np.digitize(frequency, rings)
    profile = [power[ring == i].mean() for i in range(1, len(rings))]
    dark = float(rings[int(np.argmin(profile))]) + 0.01
    expected = float(1 / np.sqrt(WAVELENGTH_NM * DEFOCUS_NM))
    check(
        abs(dark - expected) < 0.03,
        f"the first dark ring is at {dark:.2f}/nm, the defocus says {expected:.2f}",
    )

    with connected() as mikro:
        world = create_space(
            mikro, "Cryo-EM · grid", dict.fromkeys("yx", Unit("nanometer"))
        )
        micrograph = mikro.create_array_dataset(
            data=recorded,
            name="Cryo-EM · micrograph",
            axes=["y", "x"],
            recorded_with=MICROSCOPE,
            recording=RECORDING,
            anchors=[CoordinateAnchorInput.histogram_anchor(recorded)],
        )
        world.register(micrograph, scale={"y": PIXEL_NM, "x": PIXEL_NM})
        same_parts(mikro.get_recording(micrograph).recorded_with, MICROSCOPE)
        here = micrograph.state_at(mikro=mikro)
        defocus = here.stated.get("defocus")
        check(defocus is not None, f"the recording reads back: a defocus of {defocus}")
        scene = mikro.create_scene(
            name="Cryo-EM · synthetic", coordinate_system=world.id
        )
        low, high = np.percentile(recorded.values, [1, 99])
        mikro.create_intensity_layer(
            lens=micrograph.lens(),
            scene=scene,
            colormap=ColorMap.GREY,
            clim_min=float(low),
            clim_max=float(high),
        )

"""Stimulated Raman: an image per molecular vibration, without a dye.

Two lasers whose difference in energy matches a vibration trade photons in the sample. The
Stokes beam is switched on and off, and a lock-in reads how much the pump lost. Tuning the
pump walks along the Raman spectrum, so every position of the SPECTRUM axis (in 1/cm) has a
light path of its own: the same but for the pump's `wavelength`. The modulation is a
MODULATOR with a `frequency`.

Run:  python generator_srs.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from kanne.scalars import Duration, Frequency, Length
from light_paths import (
    EXCITATION,
    ILLUMINATION,
    MICROMETER,
    Study,
    bandpass,
    beam,
    check,
    connected,
    counted,
    laser,
    light_path,
    objective,
    stage,
)
from rath.scalars import ID
from scipy.ndimage import gaussian_filter

from mikro import Unit
from mikro.api.schema import (
    AxisType,
    ColorMap,
    LensNominalInput,
    LightPathInput,
    ModulatorConfigInput,
    PathBeamSplitterInput,
    PathDetectorInput,
    PathLaserInput,
    PathLensInput,
    PathModulatorInput,
    PathScannerInput,
    SourceConfigInput,
    SourceNominalInput,
    SpectrumInput,
)

RNG = np.random.default_rng(20)
SHAPE = (96, 128)
PIXEL_UM = 0.25
FIRST, STEP, COUNT = 2800.0, 10.0, 21  # the Raman shifts, in 1/cm
SHIFTS = FIRST + STEP * np.arange(COUNT)
STOKES_NM = 1031.0
PULSE = Duration("2 ps")


def pump_nm(shift: float) -> float:
    """What the pump is tuned to for a Raman shift."""
    return float(1e7 / (1e7 / STOKES_NM + shift))


def spectra() -> np.ndarray:
    """Lipid (CH2 stretch, 2850) and protein (CH3 stretch, 2930)."""
    return np.stack(
        [np.exp(-(((SHIFTS - at) / w) ** 2)) for at, w in ((2850, 16), (2930, 22))]
    )


def path(shift: float) -> LightPathInput:
    """How the light went at one Raman shift."""
    return light_path(
        [
            PathLaserInput(
                id=ID("pump"),
                nominal=SourceNominalInput(
                    tunable=SpectrumInput(min=Length("700 nm"), max=Length("990 nm"))
                ),
                config=SourceConfigInput(
                    wavelength=Length(f"{pump_nm(shift):.2f} nm"), pulse_width=PULSE
                ),
            ),
            laser(
                f"{STOKES_NM} nm", "stokes", config=SourceConfigInput(pulse_width=PULSE)
            ),
            PathModulatorInput(
                id=ID("eom"),
                label="Stokes modulation",
                config=ModulatorConfigInput(frequency=Frequency("20 MHz")),
            ),
            PathBeamSplitterInput(id=ID("combiner")),
            PathScannerInput(id=ID("scanner")),
            objective(25, 1.05, "water"),
            stage(),
            PathLensInput(
                id=ID("condenser"), nominal=LensNominalInput(numerical_aperture=1.4)
            ),
            bandpass("700 nm", "990 nm"),  # the pump passes, the Stokes beam does not
            PathDetectorInput(id=ID("photodiode"), label="Photodiode and lock-in"),
        ],
        beam(["pump", "combiner"], EXCITATION),
        beam(["stokes", "eom", "combiner"], EXCITATION),
        beam(["combiner", "scanner", "objective", "stage"], EXCITATION),
        beam(["stage", "condenser", "filter", "photodiode"], ILLUMINATION),
    )


if __name__ == "__main__":
    droplets = gaussian_filter((RNG.random(SHAPE) < 0.004).astype(float), 2.0)
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]]
    cell = np.exp(-((((y - 46) / 34) ** 2 + ((x - 66) / 48) ** 2) ** 4))
    amounts = np.stack([droplets / droplets.max(), 0.5 * cell])
    expected = np.tensordot(spectra().T, amounts, axes=1)
    recorded = xr.DataArray(
        counted(50 + 2000 * expected, RNG), dims=("shift", "y", "x")
    )
    unmixed = np.linalg.lstsq(
        spectra().T, recorded.values.reshape(COUNT, -1) - 50.0, rcond=None
    )[0]
    for name, found, truth in zip(("lipid", "protein"), unmixed, amounts, strict=True):
        match = float(np.corrcoef(found, truth.ravel())[0, 1])
        check(match > 0.95, f"the spectrum separates out the {name} (r = {match:.3f})")

    with connected() as mikro:
        study = Study(
            mikro,
            "SRS · synthetic",
            {"shift": Unit("1/centimeter"), "y": MICROMETER, "x": MICROMETER},
            {"shift": AxisType.SPECTRUM},
        )
        dataset = study.acquired(
            recorded,
            [path(shift) for shift in SHIFTS],
            scale={"shift": STEP, "y": PIXEL_UM, "x": PIXEL_UM},
            shift=FIRST,
        )
        study.show(dataset, recorded, ColorMap.RED, shift=5)  # 2850 1/cm
        study.show(dataset, recorded, ColorMap.BLUE, shift=13)  # 2930 1/cm

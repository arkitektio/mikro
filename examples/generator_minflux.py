"""MINFLUX: finding a molecule with the dark centre of a beam.

A doughnut beam probes four places around a molecule. The closer its dark centre is, the
fewer photons come back, so a few hundred photons locate it to about a nanometre. There is no
image: the data is a table of localizations, and the light path hangs on the table. It
differs from STED's in one word, since the doughnut (`vortexCharge`) is the EXCITATION here.

Run:  python generator_minflux.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from kanne.scalars import Duration, Length
from light_paths import (
    EMISSION,
    EXCITATION,
    MICROMETER,
    Study,
    bandpass,
    beam,
    check,
    connected,
    laser,
    light_path,
    objective,
    same_path,
    stage,
)
from rath.scalars import ID

from mikro.api.schema import (
    ApertureConfigInput,
    AxisType,
    ColorMap,
    ColumnColorByInput,
    ColumnInput,
    ColumnRole,
    CoordinateAnchorFilter,
    CoordinateAnchorInput,
    IDFilterLookup,
    ModulatorNominalInput,
    OptikitStateInput,
    PathDetectorInput,
    PathModulatorInput,
    PathPinholeInput,
    PathScannerInput,
    ScannerConfigInput,
)

RNG = np.random.default_rng(24)
PATTERNS_NM = (150.0, 40.0)  # the probing circle's diameter, smaller once it is centred
PHOTONS = 600
REPEATS = 12  # localizations per molecule


def pores() -> np.ndarray:
    """Eight corners each of a few nuclear pores, in nm."""
    turns = np.arange(8) * np.pi / 4
    ring = 53.5 * np.stack([np.sin(turns), np.cos(turns)], axis=1)
    centres = [(200, 220), (240, 520), (480, 300), (520, 640), (300, 800)]
    return np.concatenate([ring + centre for centre in centres])


def located(molecules: np.ndarray) -> np.ndarray:
    """Where the probing puts each molecule, the pattern centred anew each round."""
    guess = molecules + RNG.normal(0, 30, molecules.shape)
    turns = np.arange(3) * 2 * np.pi / 3
    for diameter in PATTERNS_NM:
        radius = diameter / 2
        around = radius * np.stack([np.sin(turns), np.cos(turns)], axis=1)
        places = np.concatenate([np.zeros((1, 2)), around])
        away = molecules[:, None] - guess[:, None] - places
        light = (away**2).sum(axis=-1)  # the doughnut near its centre
        counts = RNG.poisson(PHOTONS * light / light.sum(axis=1, keepdims=True))
        # Differences to the middle exposure leave a linear equation per place.
        rise = (counts[:, 1:] - counts[:, :1]).astype(float)
        strength = rise.sum(axis=1, keepdims=True) / (3 * radius**2)
        along = (radius**2 - rise / strength) / 2
        guess = guess + 2 / (3 * radius**2) * along @ around
    return guess


PATH = light_path(
    [
        laser("640 nm"),
        PathModulatorInput(
            id=ID("vortex"), nominal=ModulatorNominalInput(vortex_charge=1)
        ),
        PathScannerInput(
            id=ID("scanner"), config=ScannerConfigInput(dwell_time=Duration("100 us"))
        ),
        objective(100, 1.4, "oil"),
        stage(),
        PathPinholeInput(
            id=ID("pinhole"), config=ApertureConfigInput(diameter=Length("50 um"))
        ),
        bandpass("650 nm", "720 nm"),
        PathDetectorInput(id=ID("apd")),
    ],
    beam(["laser", "vortex", "scanner", "objective", "stage"], EXCITATION),
    beam(["stage", "objective", "scanner", "pinhole", "filter", "apd"], EMISSION),
)


if __name__ == "__main__":
    molecules = np.repeat(pores(), REPEATS, axis=0)
    found = located(molecules)
    spread = float(np.median(np.abs(found - molecules))) / 0.6745
    check(spread < 2, f"a molecule is located to {spread:.1f} nm")
    localizations = pd.DataFrame(
        {
            "y": found[:, 0] / 1000,
            "x": found[:, 1] / 1000,
            "molecule": np.repeat(np.arange(len(pores())), REPEATS),
        }
    )

    with connected() as mikro:
        study = Study(mikro, "MINFLUX · synthetic")
        table = mikro.create_table_dataset(
            name="MINFLUX · localizations",
            data=localizations,
            columns=[
                ColumnInput(name="y", axis_type=AxisType.SPACE, unit=MICROMETER),
                ColumnInput(name="x", axis_type=AxisType.SPACE, unit=MICROMETER),
                ColumnInput(name="molecule", role=ColumnRole.GROUP_ID),
            ],
            anchors=[
                CoordinateAnchorInput(
                    axis_anchors=(), microscope=OptikitStateInput(light_path=PATH)
                )
            ],
        )
        study.world.register(table)
        anchors = mikro.get_anchor_states(
            CoordinateAnchorFilter(table=IDFilterLookup(exact=table.id))
        )
        same_path(next(a for a in anchors if a.microscope), PATH)
        mikro.create_point_layer(
            scene=study.scene,
            lens=table.lens().id,
            point_size=0.002,
            color_bys=[
                ColumnColorByInput(
                    table=table.id,
                    column="molecule",
                    colormap=ColorMap.DISTINCT,
                    label="Molecule",
                )
            ],
            active_color_by=0,
        )

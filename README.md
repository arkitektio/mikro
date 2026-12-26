# mikro

[![codecov](https://codecov.io/gh/arkitektio/mikro/graph/badge.svg?token=PRoouTwAGx)](https://codecov.io/gh/arkitektio/mikro)
[![PyPI version](https://badge.fury.io/py/mikro.svg)](https://pypi.org/project/mikro/)
[![PyPI pyversions](https://img.shields.io/pypi/pyversions/mikro.svg)](https://pypi.python.org/pypi/mikro/)
[![PyPI download month](https://img.shields.io/pypi/dm/mikro.svg)](https://pypi.python.org/pypi/mikro/)

The Python client for mikro, the [Arkitekt](https://arkitekt.live) service for microscopy and
imaging data. mikro-server is a GraphQL server that keeps the metadata of your data (datasets,
folders, coordinate systems, scenes, and the relations between them), while the pixels live in
object storage as [Zarr](https://zarr.dev/) (and tables as Parquet). This client gives you both as
one: typed, validated Python objects built on [rath](https://github.com/jhnnsrs/rath) and pydantic,
whose `.data` is a lazy [dask](https://docs.dask.org/) array (`.xarray_data` gives an
[xarray](https://docs.xarray.dev/) with the axes named). When you pass an array to a
mutation, mikro uploads it before the call runs, and when you read one back it downloads only the
chunks you touch.

## Installation

```bash
pip install mikro
```

mikro requires **Python 3.11+**. Extras bring in the heavier wire formats only when you need them:

| Extra | Brings in |
| --- | --- |
| `xarray` | xarray (and with it pandas), for `.xarray_data`: datasets and lenses as labelled arrays |
| `table` | pyarrow, pandas and duckdb, for querying Parquet-backed tables |
| `mesh` | `fabriks`, for uploading meshes |
| `network` | `konnektion`, for uploading graphs |
| `sparse` | `sporadik`, for sparse datasets |
| `complete` | all of the above |

Inside an arkitekt app, `pip install "arkitekt[rekuest,mikro]"` installs mikro along with arkitekt and the runtime `run(app)` needs.

## Usage

Every mikro operation is a method of the `Mikro` client. Each comes in a blocking and an
`a`-prefixed async flavour (`mikro.create_folder(...)`, `await mikro.acreate_folder(...)`). An object
that a call returns remembers the client that fetched it, so later calls on it, such as `.data`, go
through the same client.

### In an arkitekt app

Take the client by annotation (`mikro: Mikro`). arkitekt injects it. Types from
`mikro.arkitekt.specs` such as `Volume` or `Image` are lenses over a mikro dataset. Each one declares
what an action needs, and the UI then offers only datasets that fit. A run tests the same on every
lens an action takes or returns: one that does not fit the type fails the task, saying why.

```python
from arkitekt import App, Task, run
from mikro import Mikro
from mikro.arkitekt.specs import Volume

app = App("clip-volume", "0.1.0")


@app.action
def clip(volume: Volume, mikro: Mikro, task: Task) -> Volume:
    """Clip Volume

    Clips negative values and stores the result on the same grid.
    """
    source = volume.data  # a lazy dask array, axes in volume.axis_names order
    task.progress(30, f"Processing {source.shape}")
    clipped = source.clip(min=0).compute()

    result = mikro.create_array_dataset(
        data=clipped,
        scales=[],
        name="clipped",
        axes=volume.carried_axes(volume.axis_names),
        derived_from=[volume.derive_identity(value_relation="TRANSFORMED")],
    )
    return result.lens()


if __name__ == "__main__":
    run(app)
```

Datasets, tables, meshes, annotations, lenses, coordinate systems, scenes, folders and files travel
between actions by id (`@mikro/arraydataset`, `@mikro/arraylens` for an array lens, `@mikro/tablelens`,
`@mikro/scene`, ...), so an action can take them and return them directly.

### Reading only

`MikroReader` has only the operations that read, and an app that uses nothing else asks for the
scope `mikro_read` alone at login:

```python
from mikro import MikroReader

with connect(MikroReader) as mikro:
    peak = mikro.get_array_dataset(dataset_id).data.max().compute()
```

An action can take `mikro: MikroReader` too. If it takes or returns a mikro type (`Volume`,
`ArrayDataset`, ...) the app uses `Mikro` all the same, which is what fetches those. Making a lens
(`.lens()`) counts as reading. A `Mikro` is a `MikroReader`, so a function of yours that only reads
can take either.

### From a script

`connect` logs in and returns the client:

```python
import numpy as np

from arkitekt import connect
from mikro import Mikro, dataset_arrays

volume = np.random.random((2, 10, 256, 256))

with connect(Mikro) as mikro:
    folder = mikro.create_folder(name="examples")

    # `data` is level 0; `scales` holds only the coarser levels. A bare numpy or dask
    # array names its dimensions with `dims=`; an xarray.DataArray brings its own.
    level_zero, scales = dataset_arrays(volume, levels=3, dims=["c", "z", "y", "x"])

    dataset = mikro.create_array_dataset(
        data=level_zero,
        scales=scales,
        name="random volume",
        axes=["c", "z", "y", "x"],
        folder=folder.id,
    )

    again = mikro.get_array_dataset(dataset.id)
    peak = again.data.max().compute()  # downloads only what it needs
```

Use `async with connect(Mikro)` in async code, or `mikro = connect(Mikro).enter()` in Jupyter.
Inside an async loop, remember that computing `.data` downloads the data in a blocking way on that
loop.

Declared axes are checked against the array **before** it is uploaded. For example, a rank mismatch
or a missing declaration raises `ArrayDeclarationError` (tables and sparse datasets have their own
errors) before any data is sent.

### A camera frame, and tiles that sit side by side

A frame straight off a camera is a bare array. Three things make it an image someone can look at:
labelled axes, contrast limits to draw it with, and a place in physical space.

```python
import numpy as np

from mikro import Unit, canonical, dataset_arrays, space_2d
from mikro.api.schema import CoordinateAnchorInput, ScenePolicyInput


def upload(
    mikro,
    frame: np.ndarray,
    name: str,
    space,
    x_um: float,
    y_um: float,
    pixel_um: float,
):
    # 1. Name the axes. `canonical` puts them in the order the server wants (c, y, x).
    image = canonical(frame, dims=("y", "x", "c")[: frame.ndim])

    # 2. A pyramid, so a large frame opens at once, and one contrast anchor per channel.
    levels = max(1, min(4, int(np.log2(max(frame.shape[:2]) / 512)) + 1))
    level_zero, scales = dataset_arrays(image, levels=levels, method="mean")
    dataset = mikro.create_array_dataset(
        data=level_zero,
        scales=scales,
        name=name,
        axes=[str(d) for d in image.dims],
        anchors=CoordinateAnchorInput.histogram_anchors(image),
    )

    # 3. Where it is: pixel size as the scale, the stage position as the offset.
    space.register(dataset, scale={"y": pixel_um, "x": pixel_um}, x=x_um, y=y_um)
    return dataset


space = space_2d(mikro, "tile scan", unit=Unit("micrometer"))
for x_um, y_um, frame in tiles:
    upload(
        mikro, frame, f"tile {x_um:.0f} {y_um:.0f}", space, x_um, y_um, pixel_um=0.65
    )

# One scene over the space: every tile at its position.
space.stage(name="tile scan", policy=ScenePolicyInput(nchildren=len(tiles)))
```

Units and positions never go on the dataset: a physical space is a coordinate system of its own, and
`register` says where the data sits in it. Tiles registered into one space share one world, which is
what makes a viewer show them stitched by position. A single frame gets a space of its own the same
way.

`stage()` builds a scene from at most `nchildren` registered sources, **8 unless you say otherwise**.
A scan of more tiles than that needs the `policy` above, or the scene silently shows the first eight.

An action that returns the image returns a lens, not the dataset: `return dataset.lens()`.

### Working with data

```python
data = dataset.data  # level 0, a lazy dask array in dataset.axis_names order
named = dataset.xarray_data  # the same, as an xarray.DataArray (needs mikro[xarray])
coarse = dataset.level_data(2)  # a coarser pyramid level
levels = dataset.multi_scale_data()
window = dataset.lens(z=(0, 5))  # an ArrayLens: an immutable selection over the dataset
window.data  # cut to the lens' slices; window.xarray_data with names
whole = dataset.lens()  # the dataset's whole lens: read, never made
```

`isel` selects by index and `sel` by physical position, without making a lens and without xarray.
They return a `SourcedArray`: lazy, and aware of what it was read from. Slices and projections keep
that. For anything else, compute with the library you like and declare the result with `like`, saying
what became of the values. Its axes and its place are then stated for you:

```python
plane = dataset.isel(c=0, z=5)  # an index drops its axis, a slice keeps it
near = dataset.sel(z=slice(2.0, 5.0))  # in physical units, both ends included
mip = dataset.isel(c=0).max("z")

mask = plane.like(np.asarray(plane) > 40, "CATEGORIZED")
stack = dataset.isel(z=5)
labels = stack.like(
    segment(np.asarray(stack)), "CATEGORIZED", dims=("y", "x")
)  # the channels are gone

mikro.create_derived_array_dataset(data=mip, key="mip")
```

A lens is one row per container and selection, so the same selection asked for twice is the same
lens, and its `slices` read back the way the server normalized them. `Lens` itself is the interface
over six kinds. An `ArrayLens` selects pixels by index slices; tables, sparse datasets, meshes,
networks and annotation collections are selected by value windows instead
(`table.lens(t=(0, 10))`, `expression.lens(gene=4711)`, `collection.lens()` for the whole of one), and
a layer names a lens and nothing narrower: `mikro.create_point_layer(scene=scene.id, lens=table.lens().id)`.
That holds for a channel too. An intensity, label or phasor layer draws a lens pinning one channel
(`dataset.lens(c=0)`), an RGB layer names three of them, and a SPARSE colouring names the sparse lens
that is its slice. Which axis faces the screen is no field of the layer: a viewer reads it off the
layer's placement (`layer.as_affine`) under its own view; the GraphQL field `ArrayLens.suggestedRenderAxes` states the server's
convention for a lens nothing places yet.

### The recording: how a dataset was made

Two things say how a dataset came to be:

- `recorded_with` is the instrument it was recorded with: every part, and what goes between them, be that
  light, electrons, X-rays, radio waves or a wire. It says nothing about how anything was set.
- `recording` is what happened, as a tree of blocks. A `LoopInput` repeats what is in it along the
  data's axes, the slowest first. A `HoldInput` keeps settings for a `duration`, or while everything in it
  runs. A `ReadInput` is a detector making data. A `BlockInput` groups several. What a block has in `do`
  ran one after the other or at the same time: that is its `how`. A `RoutineInput` is something that worked
  by itself, such as an autofocus or a focus lock. A `ReconstructionInput` is around reads that some of the data's
  axes were calculated from, as those of an MR image.

A recording is a **record, not a program**. It looks like one because it has loops, but it has no
variables, no conditions and nothing that is worked out: every value is written where it was held. Nobody
runs it; it is read, one position of the data at a time. So what you would have to run to understand does
not belong in it. A stage that was moved to where the autofocus had found the focus is written down as
both: the routine found 909.7 um, and a hold kept the stage there.

Times and settings are values over the axes: constant, linear, a list, pieces, a lookup in another
dataset, or a sum of those. A constant one can be given as it is: `power="5 mW"`, `gain=2`, `in_beam=True`.
A number with a unit is a quantity, any other string a name. Written out it is a `ConstantValueInput`, which
can also say how the value is known. A block's `at` counts from the start of what is around it.

Several reads that became one value say so on the block around them: `combined` is `MEAN` for a scan that
averaged its lines, `SUM` for one that added them up, `ADAPTIVE` for coils weighted by how well they heard.
What was calculated from the data later is a dataset of its own, derived from this one.

A hold and a routine both last while what is in their `do` runs. With nothing in it, they happened once: a
pulse, an autofocus. With blocks in it, they went on all the while: a laser that stayed on, a focus lock.

A routine is optional, and what it did is only a description. It names the `parts` that took part, and can
say in words how it went, what it `found` and, in `steps`, how it worked. Nothing is worked out from that:
what it found is not how a part was set (a hold says that), and what its steps read is not data. What is in
its `do` is recorded as if the routine were not there. State one when it ran, not when it was only planned.

```python
RoutineInput(
    name="Autofocus",
    parts=["stage", "camera"],
    description="Eleven images over 10 um around the last focus; the sharpest won.",
    found=[StageSettingsInput(part="stage", z="909.7 um")],
)
```

A camera or detector that can work in several ways has two places for it: `modes` on the part, in what it
is sold as, lists what it can do (`INTEGRATING`, `COUNTING`, or `CHANGES` for an event camera), and `mode`
in its settings says which it did. One with a single mode need not say it again.

```python
from datetime import datetime, timezone

from mikro.api.schema import (
    BlockOrder,
    CameraInput,
    CameraSettingsInput,
    ConstantValueInput,
    HoldInput,
    KnownBy,
    LaserInput,
    LaserSettingsInput,
    LightEdgeInput,
    LightRole,
    LinearValueInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    SampleInput,
    SliceInput,
)

exposure = ConstantValueInput(quantity="50 ms", known_by=KnownBy.SET)
gain = CameraSettingsInput(part="camera", gain=2)

mikro.state_recording(
    dataset=stack,
    started_at=datetime(2026, 3, 1, 9, 0, tzinfo=timezone.utc),
    recorded_with=RecordedWithInput(
        elements=[
            LaserInput(id="violet", label="405 nm"),
            LaserInput(id="blue", label="488 nm"),
            SampleInput(id="sample"),
            CameraInput(id="camera", label="Camera"),
        ],
        edges=[
            LightEdgeInput(
                source="violet", target="sample", roles=[LightRole.EXCITATION]
            ),
            LightEdgeInput(
                source="blue", target="sample", roles=[LightRole.EXCITATION]
            ),
            LightEdgeInput(
                source="sample", target="camera", roles=[LightRole.EMISSION]
            ),
        ],
    ),
    # Every 200 ms one step deeper; at each step first DAPI, then GFP.
    recording=LoopInput(
        over=[SliceInput(axis="z")],
        every="200 ms",
        how=BlockOrder.IN_TURN,
        do=[
            HoldInput(
                settings=[
                    LaserSettingsInput(part="violet", power="2 mW"),
                ],
                do=[
                    ReadInput(
                        part="camera",
                        gives=["y", "x"],
                        into=[SliceInput(axis="c", start=0, stop=1)],
                        duration=exposure,
                        settings=[gain],
                    )
                ],
            ),
            HoldInput(
                at="100 ms",
                settings=[
                    # More light the deeper it looks.
                    LaserSettingsInput(
                        part="blue",
                        power=LinearValueInput(axis="z", start="5 mW", stop="40 mW"),
                    ),
                ],
                do=[
                    ReadInput(
                        part="camera",
                        gives=["y", "x"],
                        into=[SliceInput(axis="c", start=1, stop=2)],
                        duration=exposure,
                        settings=[gain],
                    )
                ],
            ),
        ],
    ),
)
```

Edges of light can be written as beams, the parts it passed and what it was for:
`edges=[("blue", "objective", "sample", LightRole.EXCITATION)]`.

A value says how it is **known**, if you know that: `SET`, `MEASURED`, `INFERRED` (worked out from other
values in the file) or `ASSUMED` (taken from elsewhere). The last two need a `reason`:

```python
ConstantValueInput(
    quantity="25 ns",
    known_by=KnownBy.INFERRED,
    reason="one over the 40 MHz the pulse picker passed",
)
```

What a part is says so in a list beside its values:

```python
LaserInput(
    id="sted",
    nominal=SourceNominalInput(
        wavelength="775 nm",
        pulse_width="650 ps",
        basis=[
            NominalBasisInput(
                of="pulse_width",
                known_by=KnownBy.ASSUMED,
                reason="the maker's application note, not this laser's data sheet",
            )
        ],
    ),
)
```

An assumption never replaces what is known: Mikro refuses one inside a hold that says the same value for
sure. Without a source for exactly this part, leave the value out.

`create_array_dataset` takes the same `recorded_with`, `recording`, `started_at` and `ended_at`. What a channel is
called stays a coordinate anchor.

`mikro.get_recording(stack)` reads it all back, and
`mikro.get_recording_at(stack, at=[CoordinateInput(name="c", value=1)])` answers for one position: what read
it, when, what was held meanwhile, and what was stated of it.

#### What was so at one position

`state_at` asks the same of a dataset, with the parts under the names a person gave them:

```python
here = stack.state_at(c=1, z=20)

here["488 nm"]["power"]  # 18.5 mW, a quantity: .to("W").magnitude
here["Camera"].get(
    "mode"
)  # None: nobody said. ["mode"] is an error that lists what is known
here.light_path  # what this light met, each part as it was set
here.start, here.duration  # when, and for how long
print(here)  # all of it
```

- A **part** goes by its label or its id, a **setting** or a **stated** result by its name. `.stated` on a
  part lists which of its values were stated, and on the state holds all of them: `here.stated["sequence"]`.
- What was only **assumed** is in `.assumed` on a part, by its name, with the reason. `print(here)` shows
  that beside the value, and the reason for what was worked out.
- An **axis** can be left out, unless what you ask for changes along it. The error then says which to add.
- **Several reads** made some positions, as when two cameras saw the same channel. `states_at` gives them all.
- A value is what it was **while the read ran**, if it was held then, else what it was just before or after.
  `here.during`, `here.before` and `here.after` have only those. A part that was held several times, as a coil
  that sends two pulses, is picked by what it was for: `here.role("EXCITATION")["Body coil"]["flip_angle"]`.

It is one request per position. To correct a whole stack for its laser power, read the recording once
(`mikro.get_recording(stack)`) instead.

#### Finding datasets by how they were recorded

`read` finds the datasets with a read of which all of it is true: a 561 nm laser through a high aperture,
with nothing said of a depletion beam, and at most 100 ms per readout:

```python
from mikro.api.schema import (
    ArrayDatasetFilter,
    LaserFilterInput,
    ObjectiveFilterInput,
    RangeInput,
    ReadFilterInput,
)

mikro.get_array_datasets(
    filters=ArrayDatasetFilter(
        read=ReadFilterInput(
            parts=[
                LaserFilterInput(wavelength=("556 nm", "566 nm")),
                ObjectiveFilterInput(numerical_aperture=(1.3, None)),
            ],
            without=[LaserFilterInput(role=["DEPLETION"])],
            duration=RangeInput(max="100 ms"),
        )
    )
)
```

- A **range** is a pair, with `None` for an open side, or a `RangeInput`. A value with a unit is text (or a
  pint quantity), one without is a number.
- Laser and objective are of the **same read**: a laser of one channel and an objective of another do not match.
  To ask for two channels, join two filters with `and_`.
- `stated` asks for what the machine claimed: `ClaimFilterInput(kind=ClaimKind.B_VALUE, number=("1000 s/mm**2", None))`.
- What nobody recorded is **not found**. The same `read` finds tables.

A table that an instrument recorded, a row per event, takes the same `recorded_with`, `recording`,
`started_at`, `ended_at` and `stated` in `create_table_dataset`, or later in `state_table_recording`, and has
the same `state_at`. The events of an event camera, with the columns `t`, `y`, `x` and `brighter`:

```python
from mikro.api.schema import HoldInput, LaserSettingsInput, ReadInput

HoldInput(
    settings=[LaserSettingsInput(part="blue", power="2 mW")],
    do=[ReadInput(part="camera", gives=["t", "y", "x"], duration="10 s")],
)
```

A column whose values were measured, as `t` here in microseconds, is what a read `gives`: no loop runs over
it. How many positions the others have nobody knows, so a loop over one says its own `stop`:
`SliceInput(axis="y", stop=512)`.

#### What was done, and what came of it

`settings` say what the hardware did, and nothing else: a laser's power, a lens's current, a coil's
voltage. What the machine says that came to is a result, and goes in `stated`: a flip angle, a b-value, a
magnification, a light sheet's thickness. It stands where it holds, on the `HoldInput` or the `ReadInput` it
came of, or on the whole recording. What was measured is in neither: that is the specimen that `measures`
the dataset.

```python
from mikro.api.schema import ClaimInput, ClaimKind, ElectronLensSettingsInput

lens = HoldInput(
    settings=[ElectronLensSettingsInput(part="objective", current="1.62 A")],
    stated=[
        ClaimInput(kind=ClaimKind.DEFOCUS, part="objective", value="1.5 um"),
    ],
    do=[ReadInput(part="camera", gives=["y", "x"])],
)
```

#### Data that was calculated from what was read

An axis of the data is made in one of three ways: a loop runs `over` it, a read `gives` it (or makes a
position of it, `into`), or it was calculated. In most data a pixel is of one read. In a structured
illumination image it is not: it was calculated from fifteen pictures, which are gone. What was read has
axes of its own, and they are known inside the `ReconstructionInput` only:

```python
from mikro.api.schema import (
    ListValueInput,
    ModulatorSettingsInput,
    RawAxisInput,
    ReconstructedBy,
    ReconstructionInput,
)

fourier = ReconstructedBy.FOURIER

sim = ReconstructionInput(
    axes=[
        RawAxisInput(name="angle", size=3, becomes=["y", "x"], by=fourier),
        RawAxisInput(name="phase", size=5, becomes=["y", "x"], by=fourier),
        RawAxisInput(name="row", size=1024, becomes=["y"], by=fourier),
        RawAxisInput(name="column", size=1024, becomes=["x"], by=fourier),
    ],
    do=[
        LoopInput(
            over=[SliceInput(axis="angle"), SliceInput(axis="phase")],
            do=[
                HoldInput(
                    settings=[
                        LaserSettingsInput(part="blue", power="5 mW"),
                        ModulatorSettingsInput(
                            part="grating",
                            angle=ListValueInput(
                                axes=["angle"], numbers=[0, 60, 120], unit="deg"
                            ),
                            phase=LinearValueInput(
                                axis="phase", start="0 deg", step="72 deg"
                            ),
                        ),
                    ],
                    do=[ReadInput(part="camera", gives=["row", "column"])],
                )
            ],
        )
    ],
)
```

It goes into the `recording` like any block: a loop over `t` or `z` around it is a loop as always. Whoever
has what was read uploads that instead, with `angle` and `phase` as axes, and needs none of this.

#### Any other instrument

It is the same with an electron microscope, a CT scanner, an electrophysiology rig or an MR scanner: hold
the settings of a part, read with another. Only the parts have other names, and what goes between them is a
`LightEdgeInput`, `ElectronEdgeInput`, `IonEdgeInput`, `XrayEdgeInput`, `RadioEdgeInput`, `FieldEdgeInput` or
`WireEdgeInput`. An MR scanner has a coil that
transmits where a microscope has a laser, and one that receives where that has a camera. What it reads are
lines of frequencies, so its images are calculated:

```python
from mikro.api.schema import (
    ClaimInput,
    ClaimKind,
    CoilInput,
    CoilNominalInput,
    CoilSettingsInput,
    HoldRole,
    RadioEdgeInput,
)

mikro.state_recording(
    dataset=brain,
    recorded_with=RecordedWithInput(
        elements=[
            CoilInput(id="body", nominal=CoilNominalInput(transmits=True)),
            SampleInput(id="brain"),
            CoilInput(id="head", nominal=CoilNominalInput(receives=True, channels=32)),
        ],
        edges=[
            RadioEdgeInput(source="body", target="brain"),
            RadioEdgeInput(source="brain", target="head"),
        ],
    ),
    recording=ReconstructionInput(
        method="GRAPPA",
        axes=[
            RawAxisInput(
                name="ky", size=256, becomes=["y"], by=fourier, acceleration=2
            ),
            # The middle decides the contrast.
            RawAxisInput(
                name="kz", size=176, becomes=["z"], by=fourier, center_index=88
            ),
            RawAxisInput(
                name="kx", size=512, becomes=["x"], by=fourier, oversampling=2
            ),
        ],
        how=BlockOrder.IN_TURN,
        do=[
            LoopInput(
                over=[SliceInput(axis="ky")],
                every="2.3 s",  # TR
                how=BlockOrder.IN_TURN,
                do=[
                    HoldInput(
                        role=HoldRole.INVERSION,
                        at="0 ms",
                        settings=[CoilSettingsInput(part="body")],
                    ),
                    LoopInput(
                        over=[SliceInput(axis="kz")],
                        at="284 ms",
                        every="7 ms",
                        how=BlockOrder.IN_TURN,
                        do=[
                            HoldInput(
                                role=HoldRole.EXCITATION,
                                at="0 ms",
                                settings=[CoilSettingsInput(part="body")],
                                stated=[
                                    ClaimInput(
                                        kind=ClaimKind.FLIP_ANGLE,
                                        part="body",
                                        value="9 deg",
                                    )
                                ],
                            ),
                            ReadInput(
                                part="head",
                                gives=["kx"],
                                at="3 ms",
                            ),
                        ],
                    ),
                ],
            )
        ],
    ),
)
```

`get_recording_at` then says of each pulse in `held` how long after it the middle was read, in
`until_read`: 3 ms for the excitation, which is TE, and 903 ms for the inversion, which less TE is TI.

A `duration` nobody stated is left out, and so is a pulse that no header names. A header that only has TR,
TE and a flip angle does not say how the lines were gone through: then the loop has a `name` and no axis,
and one read `gives=["ky", "kx"]`.

What the values themselves are, when they are not simply how much signal there was, is the `meaning` of an
anchor: a phase in rad, a velocity in cm/s, a CT's HU.

### A chart: data along one axis

A scene is a place; a chart is one metric axis with values read off it. It adopts a space with
exactly one unit-carrying axis, and a layer is drawn where the edge into that space lays it:

```python
from mikro.api.schema import AxisType, PhysicalAxisInput

chart = mikro.create_chart(
    name="ΔF/F",
    axis=PhysicalAxisInput(name="t", type=AxisType.TIME, unit=Unit("second")),
)
chart.world.register(traces, scale={"t": 0.05})  # a (cell, t) array, 50 ms per sample

layer = mikro.create_trace_chart_layer(chart=chart.id, lens=traces.lens().id)
layer.along_axis, layer.series_axis  # ("t", "cell"): one line per cell
```

`create_series_chart_layer` draws a table's value column, `create_annotation_chart_layer` makes a
surface to draw marks on, and `space.chart()` bootstraps a chart from what is already registered.

[`examples/`](examples/README.md) holds ten self-contained scripts. Each one simulates an imaging
modality (SMLM, calcium imaging, high-content screening, CLEM, MRI, tractography, ...) and composes
it into a mikro scene, and together they use every layer kind the API offers.

### Scalars: one value about one thing

A scalar is one value a process computed or someone counted: a quantity (`magnitude` in a `unit`
pint reads) or a `code`, never both, under a key namespaced by whoever measured it. It lives in a
space with no axes, and `derived_from` names what it was computed from, without a `transform`.

```python
from mikro.api.schema import (
    AnnotationDerivedFromInput,
    DatasetDerivedFromInput,
    ScalarInput,
)

mikro.create_scalar_dataset(
    key="my_app/mean_intensity",
    magnitude=812.4,
    unit="dimensionless",
    derived_from=[DatasetDerivedFromInput(dataset=dataset.id)],
)
# Up to 1000 in one transaction.
mikro.create_scalar_datasets(
    scalars=[
        ScalarInput(
            key="my_app/area",
            magnitude=a,
            unit="µm**2",
            derived_from=[AnnotationDerivedFromInput(annotation=roi.id)],
        )
        for roi, a in zip(rois, areas)
    ]
)
```

A scalar is immutable: a correction `supersedes` it, with the same key. It travels between
actions as `@mikro/scalardataset`.

### Entities, mentions and protocols

An entity is a thing in the world (Mouse 7, Slice 3, Cell 12), of a kind, and `part_of` another.
Data points at it through mentions: an anchor or a scalar MEASURES it, a shape or an instance-mask
label MARKS it; a channel LABELS a kind, a shape or a semantic-mask label CLASSIFIES as one.
A protocol event records what was done to entities, and when; a measurement event records when data
was acquired, and of which specimen. A kind's `category` says what its entities are: SPECIMEN
(measured), STRUCTURE (found in one) or REAGENT (applied to one). A project collects entities for one piece of work; their parts come along.

```python
mouse = mikro.create_entity(
    name="Mouse 7",
    kind_key="Animal",
    kind_category=KindCategory.SPECIMEN,
    reference="mgi:animal/4411",
)
inject = mikro.create_protocol(
    name="AAV injection", roles=[RoleInput(key="subject", kinds=["Animal"], min=1)]
)
mikro.record_protocol_event(
    protocol=inject.id,
    start=when,
    participants=[ParticipantInput(role="subject", entity=mouse.id)],
)
mikro.create_instance_mention(
    verb=InstanceVerb.MARKS,
    entity=mouse.id,
    source=MentionSourceInput(annotation=roi.id),
)
mikro.list_entities(filters=EntityFilter(underwent=UnderwentInput(protocol=inject.id)))
mikro.record_measurement(
    start=when,
    name="Confocal",
    measured=[
        MeasuredInput(
            source=MentionSourceInput(anchor=anchor.id),
            entity=slice_.id,
        )
    ],
)
study = mikro.create_project(name="AIS development", entities=[mouse.id])
mikro.list_entities(
    filters=EntityFilter(project=InProjectInput(project=study.id))
)  # Mouse 7 and its slices
```

### Standalone

Outside arkitekt, you build the client yourself from a `MikroRath` and a `DataLayer`, and you use it
as a context manager:

```python
from mikro import Mikro
from mikro.datalayer import DataLayer
from mikro.rath import MikroRath

mikro = Mikro(rath=MikroRath(link=...), datalayer=DataLayer(...))

with mikro:
    folder = mikro.create_folder(name="examples")
```

`tests/stack.py` shows the complete wiring against a local deployment.

## Prerequisites

mikro needs a running mikro-server to connect to. The easiest option is an
[Arkitekt](https://arkitekt.live) deployment. For a local test server,
`tests/integration/docker-compose.yml` starts mikro together with a database and S3-compatible
object storage.

## Development

The generated API (`mikro/api/schema.py`, and the `schema_*.py` it exports) is produced by [turms](https://github.com/jhnnsrs/turms)
from the schema and the documents in `graphql/` (see `graphql.config.yaml`).

```bash
uv run pytest -m "not integration"   # no server needed
uv run pytest -m integration          # a real mikro deployment via dokker
```

See [RELEASING.md](RELEASING.md) for how versions are cut.

## License

MIT, see [LICENSE](LICENSE).

# Examples — synthetic modality generators

Twenty-six scripts, each simulating one microscopy/imaging modality and composing it into
a mikro scene. Every script is deterministic (fixed seed), checks
its own ground truth locally, and supports `--dry-run` (generate + self-check,
upload nothing). Together they exercise every layer kind the API offers.

| Script | Modality | What it shows |
|---|---|---|
| `generator_smlm.py` | Single-molecule localization (dSTORM-like) | localization table → **PointLayer**, super-resolution render, raw blinking movie; mixed-resolution shared world |
| `generator_spt.py` | Single-particle tracking | trajectory table → **TrackLayer** (2D+t; renderer orders by `(track_id, t)` — declare the time column literally `t`) |
| `generator_hyperspectral.py` | Lambda-stack / spectral imaging | **SPECTRUM axis**, spectral **PhasorLayer** + phasor histogram, linear unmixing → one IntensityLayer per channel |
| `generator_calcium.py` | Functional calcium imaging | movie + **LabelLayer** whose picker mixes table colorBys with **sparse ΔF/F slices at time positions** |
| `generator_hcs_plate.py` | High-content screening | many fields placed by `world.grid_cell(...)`, per-well table doubling as a plate heat-map PointLayer |
| `generator_clem.py` | Correlative light–EM | one specimen, two grids, joined by a **top-level AFFINE registration edge** (rotation + scale + offset as one claim) |
| `generator_dti_tractography.py` | Diffusion MRI tractography | FA volume, DISPLACEMENT-axis field → bootstrap-inferred **VectorLayer**, streamlines as a **3D TrackLayer**, glass-brain **MeshLayer** |
| `generator_mri_multicontrast.py` | Structural MRI | T1/T2/FLAIR as one channel-axis dataset (`stage(kind=VOLUME)` = one MIP per contrast) + tissue LabelLayer |
| `generator_fmri.py` | BOLD fMRI | 4D series, GLM z-map thresholded by its contrast window, ROI picker with sparse percent-signal-change slices |
| `generator_cell_morphology.py` | Phenotypic profiling | cells drawn in a field, a measurement table **keyed to the mask**, a **PCA table derived row for row** (IDENTITY over the frame) with k-means clusters beside the truth; label layer coloured by cluster, charts of values side by side (`ChartLayout.STACKED`), a box per phenotype, a gate |
| `generator_tractography_network.py` | Tractography, graph-encoded | the SAME streamlines as the DTI script (which it imports), shipped through konnektion as a **NetworkLayer** with per-node vocabulary and taper |

### How the image was made

These fifteen are about the light path: what the light went through, what it was for, and
how each piece was set. They are short, and share `light_paths.py`, which has the common parts, uploads, and reads
the path back. The light's way is written as beams, the elements it passed and what it was
for: `edges=[("stage", "objective", "filter", "camera", LightRole.EMISSION)]`.

| Script | Modality | What its light path says |
|---|---|---|
| `generator_transmitted_light.py` | Bright field, dark field, phase contrast | one path per channel: a ring stop (`innerDiameter`), a phase ring (PHASE_PLATE `retardance`), and SCATTER instead of ILLUMINATION after the sample in dark field |
| `generator_light_sheet.py` | Light sheet | an illumination objective of its own; the sheet's `incidence`, `thickness` and `field` on the edge to the sample |
| `generator_sim.py` | Structured illumination | one path per raw frame, with the stripes' `period`, `angle` and `phase`; the reconstruction is **derived** at half the pixel |
| `generator_sted.py` | STED beside confocal | a DEPLETION beam through a vortex plate (`vortexCharge`), pulse timing, a detector `gate` |
| `generator_flim.py` | Fluorescence lifetime | **MICROTIME axis**, `repetitionRate`, `timeResolution`, `deadTime`; a lifetime **PhasorLayer** |
| `generator_two_photon.py` | Two-photon and second harmonic | `photons=2`, a tunable laser, one detector behind the objective and one behind the condenser |
| `generator_tirf.py` | TIRF beside epi-fluorescence | the same path twice, but for the `incidence` of the laser |
| `generator_holography.py` | Quantitative phase | a REFERENCE arm that never touches the sample; the phase is **derived** |
| `generator_iscat.py` | Interferometric scattering | light with two roles at once, SCATTER and REFERENCE |
| `generator_srs.py` | Stimulated Raman | **SPECTRUM axis in 1/cm**, one path per position with the pump's wavelength, a MODULATOR's `subkind` EOM and `frequency` |
| `generator_brillouin.py` | Brillouin | **SPECTRUM axis in GHz**, a DISPERSER with its `freeSpectralRange`; the shift map is **derived** |
| `generator_oct.py` | Optical coherence tomography | a source's `bandwidth`, a REFERENCE mirror, a grating (DISPERSER) before a line camera |
| `generator_airyscan.py` | Image scanning | one DETECTOR of 32 `elements`, one raw frame each; the sharper image is **derived** |
| `generator_minflux.py` | MINFLUX | no image: the light path hangs on the localization **table** |
| `generator_cryo_em.py` | Cryo-EM | no light: an electron microscope's state (emkit) with voltage, defocus and dose |

## Conventions the scripts share

- Local generation first, `--dry-run` guard, then
  `with connect(Mikro, identifier="...") as mikro:` (the light path scripts have both in
  `light_paths.connected`).
- Fields and volumes are deliberately non-square/non-cubic so a y/x transpose
  fails the self-checks instead of drawing rotated.
- One shared world per scene; each dataset's pixel/voxel/frame size lives on its
  registration edge (`world.register(ds, scale=...)`), never on the axes.
- A table's axis-typed columns, in file order, ARE its space; coordinate columns
  are declared in array order (`z, y, x` — `x, y, z` transposes silently).
- A vector layer exists only via scene bootstrap, and only under an **empty**
  `ScenePolicyInput()` — an explicit `kind=` overrides the DISPLACEMENT inference
  (see `generator_dti_tractography.py`).

## Testing

The integration suite runs every script end-to-end against the dokker test
stack — `tests/test_examples.py` stubs `arkitekt.connect` and lets each
script's own self-checks and round-trip assertions do the judging:

```bash
uv run pytest tests/test_examples.py -m integration
```

A new script here must be added to that file's `SCRIPTS` list (a collection-time
guard fails otherwise).

## Extra dependencies

Beyond `mikro` + numpy/xarray/pandas: `scipy` and `scikit-image`
(most scripts), `trimesh` + the `fabriks` checkout (mesh scripts), `sporadik`
(sparse matrices), `konnektion` (the network tractography). The two tractography
scripts must sit in the same directory (one imports the other's phantom).

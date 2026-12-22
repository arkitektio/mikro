"""What the inputs take in place of their own types, and what they do not guess."""

import pytest
from pydantic import ValidationError

from mikro.api.schema import (
    AxisAnchorInput,
    CoordinateAnchorInput,
    FilterNominalInput,
    LightPathEdgeInput,
    LightPathInput,
    LightRole,
    PartIdentifierInput,
    PathLaserInput,
    PathMirrorInput,
    SourceNominalInput,
    SpectrumInput,
)


def test_the_short_form_is_the_long_form() -> None:
    laser = PathLaserInput(id="laser", nominal=SourceNominalInput(wavelength="488 nm"))
    path = LightPathInput(
        elements=[laser, PathMirrorInput(id="m"), PathMirrorInput(id="n")],
        edges=[
            (laser, "m", "n", LightRole.EXCITATION),
            LightPathEdgeInput(source="n", target="m", roles=LightRole.EMISSION),
        ],
    )
    lit = (LightRole.EXCITATION,)
    assert path.edges == (
        LightPathEdgeInput(source="laser", target="m", roles=lit),
        LightPathEdgeInput(source="m", target="n", roles=lit),
        LightPathEdgeInput(source="n", target="m", roles=(LightRole.EMISSION,)),
    )

    anchor = CoordinateAnchorInput(axis_anchors={"c": 1}, microscope=path, label="DAPI")
    assert anchor.axis_anchors == (AxisAnchorInput(axis="c", value=1),)
    assert anchor.microscope and anchor.microscope.light_path == path
    assert anchor.label and anchor.label.label == "DAPI"
    # Only what was given is sent: a default the server knows is not made explicit.
    assert set(anchor.model_dump(by_alias=True, exclude_unset=True)) == {
        "axisAnchors",
        "microscope",
        "label",
    }

    window = SpectrumInput(min="500 nm", max="550 nm")
    assert FilterNominalInput(bands=[("500 nm", "550 nm")]).bands == (window,)


@pytest.mark.parametrize(
    ("model", "given"),
    [
        (SourceNominalInput, {"wavelength": 488}),  # of what?
        (FilterNominalInput, {"bands": [("500 nm", "520 nm", "550 nm")]}),
        (LightPathInput, {"elements": [], "edges": [("laser",)]}),
        (PartIdentifierInput, "SN-1"),  # a serial, or an article number?
    ],
)
def test_nothing_is_guessed(model: type[SourceNominalInput], given: object) -> None:
    with pytest.raises(ValidationError):
        model.model_validate(given)

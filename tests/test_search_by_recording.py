"""Datasets by how they were recorded, and kinds by what they encode, as the server takes them."""

import pint
import pytest
from pydantic import ValidationError

from mikro.api.schema import (
    ArrayDatasetFilter,
    BehaviourInputEncodes,
    ClaimFilterInput,
    ClaimKind,
    EncodedInput,
    EncodesInput,
    EntityKindFilter,
    LaserFilterInput,
    ModulatorFilterInput,
    ObjectiveFilterInput,
    RangeInput,
    ReadFilterInput,
)


def sent(
    model: ArrayDatasetFilter | EntityKindFilter | BehaviourInputEncodes,
) -> object:
    return model.model_dump(mode="json", by_alias=True, exclude_unset=True)


def test_a_range_is_given_as_a_pair_with_or_without_units() -> None:
    nm = pint.UnitRegistry().nm
    looked_for = ArrayDatasetFilter(
        read=ReadFilterInput(
            parts=[
                LaserFilterInput(wavelength=("556 nm", 566 * nm)),
                ObjectiveFilterInput(numerical_aperture=(1.3, None)),
            ],
            without=[ModulatorFilterInput()],
            stated=[
                ClaimFilterInput(kind=ClaimKind.B_VALUE, number=("1000 s/mm**2", None))
            ],
            duration=RangeInput(max="100 ms"),
        )
    )

    assert sent(looked_for) == {
        "read": {
            "parts": [
                {"kind": "LASER", "wavelength": {"min": "556 nm", "max": "566 nm"}},
                {"kind": "OBJECTIVE", "numericalAperture": {"min": 1.3, "max": None}},
            ],
            "without": [{"kind": "MODULATOR"}],
            "stated": [
                {
                    "kind": "B_VALUE",
                    "number": {"min": "1000.0 s / mm ** 2", "max": None},
                }
            ],
            "duration": {"max": "100 ms"},
        }
    }


def test_a_unit_nobody_knows_is_refused_before_it_is_sent() -> None:
    with pytest.raises(ValidationError):
        LaserFilterInput(wavelength=("556 nanofoos", None))


def test_a_kind_encodes_a_product_and_is_found_by_it() -> None:
    assert sent(
        BehaviourInputEncodes(
            encodes=EncodesInput(product="7", promoter="8", needs=["9"])
        )
    ) == {"encodes": {"product": "7", "promoter": "8", "needs": ["9"]}}
    assert sent(EntityKindFilter(encodes=EncodedInput(product="7"))) == {
        "encodes": {"product": "7"}
    }

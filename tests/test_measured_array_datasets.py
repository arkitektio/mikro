"""What `get_measured_array_datasets` puts on the wire. No server.

`Mikro._serialize` is the step every call takes before its middlewares: the
arguments validated and dumped by their GraphQL names, unset fields left out so
the server applies its own defaults.
"""

from rath.scalars import ID

from mikro.api.schema import (
    ChannelEvidence,
    ChannelInput,
    EntityFilter,
    EntityKindFilter,
    GetMeasuredArrayDatasetsQuery,
    MeasuredArrayDatasetFilter,
    OffsetPaginationInput,
    StoredInInput,
    UnderwentInput,
)
from mikro.mikro import Mikro


def test_datasets_about_what_underwent_an_application_of_a_carrier() -> None:
    """Every dataset of a mouse whose injection applied a lot carrying Alexa 488,
    kept in one freezer, seen through a channel known to show MAP2."""
    filters = MeasuredArrayDatasetFilter(
        about=EntityFilter(
            underwent=UnderwentInput(applied=EntityFilter(carries=ID("alexa-488"))),
            stored_in=StoredInInput(storage=ID("freezer-2"), inherited=False),
        ),
        channel=ChannelInput(shows=ID("map2"), evidence=(ChannelEvidence.ASSERTED,)),
        has_physical_space=True,
    )

    wire = Mikro._serialize(
        GetMeasuredArrayDatasetsQuery,
        {"filters": filters, "pagination": OffsetPaginationInput(limit=10)},
    )

    assert wire == {
        "filters": {
            # No protocol: any event that applied a matching entity.
            "about": {
                "underwent": {"applied": {"carries": "alexa-488"}},
                "storedIn": {"storage": "freezer-2", "inherited": False},
            },
            "channel": {"shows": "map2", "evidence": (ChannelEvidence.ASSERTED,)},
            "hasPhysicalSpace": True,
        },
        "pagination": {"limit": 10},
    }


def test_an_unset_inherited_is_left_to_the_server() -> None:
    """`storedIn.inherited` defaults to true on the server, so it is not sent."""
    wire = Mikro._serialize(
        GetMeasuredArrayDatasetsQuery,
        {
            "filters": MeasuredArrayDatasetFilter(
                about=EntityFilter(stored_in=StoredInInput(storage=ID("freezer-2")))
            )
        },
    )

    assert wire == {"filters": {"about": {"storedIn": {"storage": "freezer-2"}}}}


def test_a_kind_filter_takes_carries() -> None:
    """Kinds carrying a kind: every conjugate with Alexa 488 on it."""
    assert EntityKindFilter(carries=ID("alexa-488")).model_dump(
        by_alias=True, exclude_unset=True
    ) == {"carries": "alexa-488"}

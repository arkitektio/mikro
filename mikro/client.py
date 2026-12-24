"""Which client a call on a mikro object goes through.

The one passed explicitly, else the one that fetched the object: every result
remembers its client (``Mikro._origin``), so a follow-up call from an object
reaches the same server, rath and datalayer that produced it. Nothing is looked up
in what happens to be current.
"""

from typing import TYPE_CHECKING, Any, cast

from rath.origin import get_origin

from mikro.errors import NoMikroFound

if TYPE_CHECKING:
    from mikro.mikro import Mikro, MikroReader


def reader_of(obj: Any, mikro: "MikroReader | None" = None) -> "MikroReader":  # noqa: ANN401
    """The client for a call on ``obj`` that only reads: ``mikro`` if given, else the
    one that fetched it.

    Raises:
        NoMikroFound: If none was given and ``obj`` was not fetched through a
            client (built by hand, or unpickled: an origin does not travel).
    """
    if mikro is not None:
        return mikro

    from mikro.mikro import MikroReader

    origin = get_origin(obj)
    client = origin.client if origin is not None else None
    if isinstance(client, MikroReader):
        return client
    raise NoMikroFound(
        f"{type(obj).__name__} was not fetched through a Mikro client, so there is "
        "none to call through. Pass one explicitly (mikro=...)."
    )


def client_of(obj: Any, mikro: "MikroReader | None" = None) -> "Mikro":  # noqa: ANN401
    """The client for a call on ``obj`` that writes: see :func:`reader_of`.

    Raises:
        NoMikroFound: Also if that client only reads.
    """
    from mikro.mikro import Mikro, MikroReader

    client = reader_of(obj, mikro)
    if isinstance(client, MikroReader) and not isinstance(client, Mikro):
        raise NoMikroFound(
            f"This writes to mikro, and the {type(client).__name__} of this "
            f"{type(obj).__name__} only reads. Use a Mikro client, or pass one (mikro=...)."
        )
    return cast("Mikro", client)


__all__ = ["client_of", "reader_of"]

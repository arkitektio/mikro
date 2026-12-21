"""A signed lineage export as a file, and checking one offline (mikro RFC-16).

    bundle = mikro.vouch.save(client.export_lineage(roots=[...]), "analysis.lineage.zip")
    checked = mikro.vouch.verify("analysis.lineage.zip", trusted=hub_keys)
    plan = client.plan_import(envelope=mikro.vouch.envelope_of("analysis.lineage.zip"))

    report = client.commit_import(envelope=..., stores=[ImportStoreInput(payload=..., store=...)])

A bundle holds the claims, not the data: every node by digest, signed once. ``commit_import``
makes what is NEW from stores you uploaded: a store counts only if its bytes hash to the payload.
"""

import dataclasses
import json
import zipfile
from collections.abc import Mapping
from pathlib import Path
from typing import TYPE_CHECKING, Any

from arkitekt_spec import vouch

if TYPE_CHECKING:
    from mikro.api.schema import LineageExport

ENVELOPE = "lineage.dsse.json"
KEYS = "keys.json"


@dataclasses.dataclass(frozen=True)
class Checked:
    manifest: vouch.Manifest
    #: The key that signed it, by thumbprint.
    signer: str
    #: False when it was checked against the keys it came with: intact, but from anyone.
    trusted: bool


def save(export: "LineageExport", path: str | Path) -> Path:
    """Write an export as a bundle: its envelope and the exporter's public keys."""
    path = Path(path)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr(ENVELOPE, json.dumps(export.envelope, indent=2))
        bundle.writestr(KEYS, json.dumps(export.keys, indent=2))
    return path


def verify(path: str | Path, trusted: Mapping[str, Any] | None = None) -> Checked:
    """Open a bundle, or raise ``arkitekt_spec.vouch.VouchError``.

    ``trusted`` is a JWKS you got from the exporter's hub. Without it the bundle's own keys
    are used, which shows it is intact and nothing about who made it.
    """
    with zipfile.ZipFile(path) as bundle:
        envelope = vouch.Envelope.model_validate_json(bundle.read(ENVELOPE))
        own = json.loads(bundle.read(KEYS))
    keys = vouch.ed25519_verifiers(trusted if trusted is not None else own)
    manifest, signer = vouch.unseal(envelope, keys)
    return Checked(manifest=manifest, signer=signer, trusted=trusted is not None)


def envelope_of(path: str | Path) -> dict[str, Any]:
    """A bundle's envelope, as ``plan_import`` takes it."""
    with zipfile.ZipFile(path) as bundle:
        return json.loads(bundle.read(ENVELOPE))

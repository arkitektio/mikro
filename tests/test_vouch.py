"""A bundle opens with the hub's keys, and not with someone else's."""

import base64
import datetime
from pathlib import Path

import pytest
from arkitekt_spec import vouch as spec
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from rath.scalars import ID

from mikro import vouch
from mikro.api.schema import LineageExport


def _jwks(key: Ed25519PrivateKey) -> dict:
    raw = key.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    x = base64.urlsafe_b64encode(raw).rstrip(b"=").decode()
    return {"keys": [{"kty": "OKP", "crv": "Ed25519", "x": x}]}


def test_a_saved_export_is_verified_offline(tmp_path: Path) -> None:
    key = Ed25519PrivateKey.generate()
    node = spec.Node(kind="@mikro/arraydataset", fields={"key": "root"})
    manifest = spec.Manifest(
        issuer=spec.Issuer(hub="hub-1", service="mikro", organization="lab"),
        created_at="2026-12-21T12:00:00+00:00",
        roots=(node.digest(),),
        entries=(spec.Entry(digest=node.digest(), node=node, labels={"name": "Raw"}),),
    )
    jwks = _jwks(key)
    keyid = spec.thumbprint(jwks["keys"][0])
    envelope = spec.seal(manifest, keyid=keyid, sign=key.sign)
    export = LineageExport(
        id=ID("1"),
        sequence=1,
        digest=manifest.digest(),
        roots=(ID("dataset:1"),),
        nodeCount=1,
        keyid=keyid,
        envelope=envelope.model_dump(mode="json", by_alias=True),
        keys=jwks,
        createdAt=datetime.datetime.now(datetime.UTC),
    )

    path = vouch.save(export, tmp_path / "raw.lineage.zip")

    assert not vouch.verify(path).trusted
    checked = vouch.verify(path, trusted=jwks)
    assert checked.trusted and checked.signer == keyid
    assert checked.manifest.entries[0].labels == {"name": "Raw"}
    with pytest.raises(spec.VouchError):
        vouch.verify(path, trusted=_jwks(Ed25519PrivateKey.generate()))

from kanne.scalars import Length
from pydantic import ConfigDict, Field
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel
from .enums import KindSource

class LookupKindsQueryLookupKinds(_DeferredModel):
    """An entry found in a public database: what a kind could be named by, and the facts it brings"""
    typename: Literal['KindCandidate'] = Field(alias='__typename', default='KindCandidate', exclude=True)
    source: KindSource
    accession: str
    label: str
    description: str | None = Field(default=None)
    url: str
    smiles: str | None = Field(default=None)
    'PubChem: its structure'
    formula: str | None = Field(default=None)
    'PubChem: its molecular formula'
    molecular_weight: float | None = Field(default=None, alias='molecularWeight')
    'PubChem: its molecular weight (g/mol)'
    excitation_peak: Length | None = Field(default=None, alias='excitationPeak')
    'FPbase: its excitation peak'
    emission_peak: Length | None = Field(default=None, alias='emissionPeak')
    'FPbase: its emission peak'
    organism: str | None = Field(default=None)
    'UniProt: the organism'
    host: str | None = Field(default=None)
    'Antibody Registry: the species it was raised in'
    target: str | None = Field(default=None)
    'Antibody Registry: its target'
    conjugate: str | None = Field(default=None)
    'Antibody Registry: what it is conjugated to'
    model_config = ConfigDict(frozen=True)

class LookupKindsQuery(_DeferredModel):
    """ Search a public database for entries to name a kind by; nothing is stored."""
    lookup_kinds: tuple[LookupKindsQueryLookupKinds, ...] = Field(alias='lookupKinds')
    'Search a public database (PubChem, UniProt, FPbase, Antibody Registry) for entries to name a kind by, with the facts they bring: structure, peaks, host and target. Nothing is stored'

    class Arguments(_DeferredModel):
        database: KindSource
        search: str
        limit: Annotated[int | None, GraphQLDefault('8')] = Field(default=None)

    class Meta:
        document = 'query LookupKinds($database: KindSource!, $search: String!, $limit: Int = 8) {\n  lookupKinds(database: $database, search: $search, limit: $limit) {\n    source\n    accession\n    label\n    description\n    url\n    smiles\n    formula\n    molecularWeight\n    excitationPeak\n    emissionPeak\n    organism\n    host\n    target\n    conjugate\n    __typename\n  }\n}'
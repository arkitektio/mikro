from collections.abc import Iterable
from pydantic import BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_LineageExport
from .lineage_export import LineageExport
from .lineage_root_input import LineageRootInput

class ExportLineageInput(_DeferredModel):
    """What to sign: the lineage of some roots"""
    roots: tuple['LineageRootInput', ...] = Field(description='The nodes to export, with everything they were made from')
    down: Annotated[int | None, GraphQLDefault('10'), BeforeValidator(_not_null)] = Field(default=None, description='How many hops of what was made from them to include')
    'How many hops of what was made from them to include\nDefault: 10'
    up: int | None = Field(default=None, description='Ancestors more than this many hops above a root go out as stubs: named by digest, not disclosed. Null discloses all')

    @_signature_only
    def __init__(self, *, roots: 'Iterable[LineageRootInput]', down: 'int'=..., up: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ExportLineageMutation(_DeferredModel):
    """No documentation found for this operation."""
    export_lineage: LineageExport = Field(alias='exportLineage')
    "Sign the lineage of some roots with this instance's key and log it: a manifest of every node by digest, in a DSSE envelope. Refused while any node's bytes are not hashed or a digest is not final. A signed claim that this instance recorded this, not a backup"

    class Arguments(_DeferredModel):
        input: ExportLineageInput

    class Meta:
        document = '\n\n'.join((_fragment_LineageExport, 'mutation ExportLineage($input: ExportLineageInput!) {\n  exportLineage(input: $input) {\n    ...LineageExport\n    __typename\n  }\n}'))
from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_LineageExport
from .lineage_export import LineageExport

class LineageExportsQuery(_DeferredModel):
    """No documentation found for this operation."""
    lineage_exports: tuple[LineageExport, ...] = Field(alias='lineageExports')
    "The organization's signed lineage exports, newest first"

    class Arguments(_DeferredModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_LineageExport, 'query LineageExports {\n  lineageExports {\n    ...LineageExport\n    __typename\n  }\n}'))
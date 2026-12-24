from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .base import _DeferredModel, _signature_only

class RecordReadoutExportInput(_DeferredModel):
    """Say a table is what a readout read: the version, and how many members. Refused to anyone blind to its project"""
    readout: ID = Field(description='The readout version it read')
    table: ID = Field(description='The table it wrote')
    rows: int = Field(description='How many members it read')

    @_signature_only
    def __init__(self, *, readout: 'IDCoercible', table: 'IDCoercible', rows: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordReadoutExportMutationRecordReadoutExportReadout(_DeferredModel):
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    version: int
    model_config = ConfigDict(frozen=True)

class RecordReadoutExportMutationRecordReadoutExport(_DeferredModel):
    """A readout written out as a table: which version, of how many members, into which table"""
    typename: Literal['ReadoutExport'] = Field(alias='__typename', default='ReadoutExport', exclude=True)
    id: ID
    rows: int
    readout: RecordReadoutExportMutationRecordReadoutExportReadout
    'The version it read'
    model_config = ConfigDict(frozen=True)

class RecordReadoutExportMutation(_DeferredModel):
    """ Say a table is what a readout version read: an export's last step."""
    record_readout_export: RecordReadoutExportMutationRecordReadoutExport = Field(alias='recordReadoutExport')
    "Say a table is what a project's readout read (its version, how many members): what an export does once it has written the table. Refused to anyone blind to the project"

    class Arguments(_DeferredModel):
        input: RecordReadoutExportInput

    class Meta:
        document = 'mutation RecordReadoutExport($input: RecordReadoutExportInput!) {\n  recordReadoutExport(input: $input) {\n    id\n    rows\n    readout {\n      version\n      __typename\n    }\n    __typename\n  }\n}'
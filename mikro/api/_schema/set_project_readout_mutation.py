from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_ReadoutMeasure, _fragment_ReadoutPath
from .readout_measure import ReadoutMeasure
from .readout_measure_input import ReadoutMeasureInput
from .readout_path_input import ReadoutPathInput

class SetProjectReadoutInput(_DeferredModel):
    """A new version of a project's readout: its rows (a slot's members) and its measures. Its owner only"""
    project: ID
    slot: str | None = Field(default=None, description="The slot whose members are its rows; the first slot's (or every member) when none")
    measures: tuple[ReadoutMeasureInput, ...]
    path: ReadoutPathInput | None = Field(default=None, description="Its rows as a path down each member's measured data, to the table its TABLE columns read")
    computed_only: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('computed_only', 'computedOnly'), serialization_alias='computedOnly', default=None, description='Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were')
    'Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were\nDefault: False'

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', slot: 'str | None'=None, measures: 'Iterable[ReadoutMeasureInput]', path: 'ReadoutPathInput | None'=None, computed_only: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetProjectReadoutMutationSetProjectReadout(_DeferredModel):
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    id: ID
    version: int
    measures: tuple[ReadoutMeasure, ...]
    model_config = ConfigDict(frozen=True)

class SetProjectReadoutMutation(_DeferredModel):
    """ A new version of a project's readout: its rows (a slot's members) and measures. Its owner only."""
    set_project_readout: SetProjectReadoutMutationSetProjectReadout = Field(alias='setProjectReadout')
    "Set what a project's members are read by: its readout's rows and measures, as a new version (unless nothing changed). Its owner only"

    class Arguments(_DeferredModel):
        input: SetProjectReadoutInput

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutPath, _fragment_ReadoutMeasure, 'mutation SetProjectReadout($input: SetProjectReadoutInput!) {\n  setProjectReadout(input: $input) {\n    id\n    version\n    measures {\n      ...ReadoutMeasure\n      __typename\n    }\n    __typename\n  }\n}'))
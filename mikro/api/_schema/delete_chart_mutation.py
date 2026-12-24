from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteChartInput(_DeferredModel):
    """Input for deleting a chart by ID. Deletes its layers and nothing they drew: the data, and the chart's world, are untouched"""
    id: ID = Field(description='The ID of the chart to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteChartMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_chart: ID = Field(alias='deleteChart')
    "Delete a chart and its layers. The data they drew and the chart's world are untouched"

    class Arguments(_DeferredModel):
        input: DeleteChartInput

    class Meta:
        document = 'mutation DeleteChart($input: DeleteChartInput!) {\n  deleteChart(input: $input)\n}'
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteChartLayerInput(BaseModel):
    """Input for deleting a chart layer by ID. Deletes the layer and nothing it drew"""
    id: ID = Field(description='The ID of the chart layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    delete_chart_layer: ID = Field(alias='deleteChartLayer')
    'Delete a chart layer. Deletes nothing it drew'

    class Arguments(BaseModel):
        input: DeleteChartLayerInput

    class Meta:
        document = 'mutation DeleteChartLayer($input: DeleteChartLayerInput!) {\n  deleteChartLayer(input: $input)\n}'
from pydantic import Field
from typing import Annotated
from .column_color_by_input import ColumnColorByInput
from .sparse_color_by_input import SparseColorByInput
LabelColorByInput = Annotated[ColumnColorByInput | SparseColorByInput, Field(discriminator='kind')]
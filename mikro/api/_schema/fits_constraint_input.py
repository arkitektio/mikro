from pydantic import ConfigDict, Field
from typing import Any
from .base import _DeferredModel

class FitsConstraintInput(_DeferredModel):
    """What one implementation can handle, as the rekuest server compiled its `Fits`: objects satisfying it are ones that implementation's agent can take. `path` comes from `Implementation.fits.compiledPath`, and only comparisons of numbers over declared descriptors and `$agent` are accepted."""
    path: str = Field(description='The formula as a PostgreSQL jsonpath.')
    agent: Any | None = Field(default=None, description="The agent's hardware the path reads as `$agent`: numbers by name.")
    model_config = ConfigDict(frozen=True, extra='forbid')
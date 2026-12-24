from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset
from .scalar_input import ScalarInput

class CreateScalarDatasetMutation(_DeferredModel):
    """ No `transform` in `derivedFrom` / `judgedFrom`: a scalar's space has no axes, so every edge is UNMAPPABLE."""
    create_scalar_dataset: ScalarDataset = Field(alias='createScalarDataset')
    'Record one value (a quantity or a code) in a space of its own with no axes, derived from what it was computed from. A value a person states (`org/cluster_count`) passes `judgedFrom` instead; that needs `mikro_judge`'

    class Arguments(_DeferredModel):
        input: ScalarInput

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'mutation CreateScalarDataset($input: ScalarInput!) {\n  createScalarDataset(input: $input) {\n    ...ScalarDataset\n    __typename\n  }\n}'))
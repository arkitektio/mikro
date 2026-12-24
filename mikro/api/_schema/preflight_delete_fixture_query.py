from pydantic import BaseModel, Field
from rath.scalars import ID
from .delete_preflight import DeletePreflight
from .documents import _fragment_DeletePreflight

class PreflightDeleteFixtureQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_fixture: DeletePreflight = Field(alias='preflightDeleteFixture')
    'What deleting this fixture would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_DeletePreflight, 'query PreflightDeleteFixture($id: ID!) {\n  preflightDeleteFixture(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'))
import builtins
from pydantic import BaseModel, ConfigDict
from typing import TYPE_CHECKING, TypeVar

class GraphQLDefault:
    """Records a GraphQL field schema default value. The client omits the field so the server applies its own default; this preserves the value for introspection."""

    def __init__(self, value: object) -> None:
        self.value = value

    def __repr__(self) -> str:
        return 'GraphQLDefault(' + repr(self.value) + ')'

class UnsetType:
    """Sentinel for arguments the caller did not provide. Such fields are omitted on serialization so the GraphQL server applies its own default."""
    _instance: 'UnsetType | None' = None

    def __new__(cls) -> 'UnsetType':
        instance = cls._instance
        if instance is None:
            instance = super().__new__(cls)
            cls._instance = instance
        return instance

    def __repr__(self) -> str:
        return 'UNSET'

    def __bool__(self) -> bool:
        return False
UNSET = UnsetType()

class _DeferredModel(BaseModel):
    model_config = ConfigDict(defer_build=True)

def _given(values: dict[str, builtins.object]) -> dict[str, builtins.object]:
    return {key: value for key, value in values.items() if value is not UNSET}
if TYPE_CHECKING:
    _Init = TypeVar('_Init')

    def _signature_only(init: _Init) -> _Init:
        ...
else:

    class _signature_only:
        """A constructor for type checkers to read: it takes itself out of its class, which keeps the constructor it inherits."""

        def __init__(self, init: object) -> None:
            pass

        def __set_name__(self, owner: type, name: str) -> None:
            delattr(owner, name)
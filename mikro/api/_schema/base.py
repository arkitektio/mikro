import builtins
import pydantic
import pydantic_core
import threading
from collections.abc import Mapping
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
_build_lock = threading.RLock()
_building: set[type] = set()

class _DeferredModel(BaseModel):
    """Is built on its first use, after the models it nests: they are shared then."""
    model_config = ConfigDict(defer_build=True)

    @classmethod
    def model_rebuild(cls, *, force: bool=False, raise_errors: bool=True, _parent_namespace_depth: int=2, _types_namespace: Mapping[str, object] | None=None) -> bool | None:
        with _build_lock:
            _building.add(cls)
            try:
                return super().model_rebuild(force=force, raise_errors=raise_errors, _parent_namespace_depth=_parent_namespace_depth + 1, _types_namespace=_types_namespace)
            finally:
                _building.discard(cls)

    @classmethod
    def __get_pydantic_core_schema__(cls, source: type[BaseModel], handler: pydantic.GetCoreSchemaHandler, /) -> pydantic_core.CoreSchema:
        if not cls.__pydantic_complete__ and cls not in _building and (len(_building) <= 4):
            cls.model_rebuild(raise_errors=False, _types_namespace={})
        return handler(source)

def _given(values: dict[str, builtins.object]) -> dict[str, builtins.object]:
    return {key: value for key, value in values.items() if value is not UNSET}

def _not_null(value: object) -> object:
    """Refuses None for what is not nullable: only what is left out gets the default of the server."""
    if value is None:
        raise ValueError('is not nullable: leave it out to get the default of the server')
    return value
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
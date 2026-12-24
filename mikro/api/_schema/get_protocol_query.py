from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Parameter, _fragment_Protocol
from .protocol import Protocol

class GetProtocolQuery(_DeferredModel):
    """No documentation found for this operation."""
    protocol: Protocol
    'Get a protocol by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_Protocol, 'query GetProtocol($id: ID!) {\n  protocol(id: $id) {\n    ...Protocol\n    __typename\n  }\n}'))
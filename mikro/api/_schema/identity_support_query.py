from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class IdentitySupportQueryIdentitySupport(BaseModel):
    """Whether this server stores identities, and whether you may see them"""
    typename: Literal['IdentitySupport'] = Field(alias='__typename', default='IdentitySupport', exclude=True)
    enabled: bool
    'Identities may be stored here; off, the server is pseudonymised'
    may_reveal: bool = Field(alias='mayReveal')
    'You are a custodian, through an app granted `mikro_identities`'
    model_config = ConfigDict(frozen=True)

class IdentitySupportQuery(BaseModel):
    """ Whether this server stores identities, and whether this caller may see them."""
    identity_support: IdentitySupportQueryIdentitySupport = Field(alias='identitySupport')
    'Whether this server stores identities (off: pseudonymised), and whether you may see them'

    class Arguments(BaseModel):
        pass

    class Meta:
        document = 'query IdentitySupport {\n  identitySupport {\n    enabled\n    mayReveal\n    __typename\n  }\n}'
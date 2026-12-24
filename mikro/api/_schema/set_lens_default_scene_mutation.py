from mikro.traits import Lensable, SceneTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _signature_only
from .enums import LensKind

class SetLensDefaultSceneInput(BaseModel):
    """Nominate the scene to open for a lens, and take its thumbnail from"""
    lens: ID = Field(description='The lens to nominate a scene for')
    scene: ID | None = Field(default=None, description='The scene to nominate, or null to clear the nomination')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetLensDefaultSceneMutationSetLensDefaultSceneDefaultScene(SceneTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBase(BaseModel):
    id: ID
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    default_scene: SetLensDefaultSceneMutationSetLensDefaultSceneDefaultScene | None = Field(default=None, alias='defaultScene')
    "The scene to open for this lens: its own nomination (`setLensDefaultScene`, or `createSceneFromLens`), falling back to its container's whole lens' while it has none. A container's nomination is its whole lens', so a whole lens answers for the container. A nomination, not a derivation"
    model_config = ConfigDict(frozen=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseAnnotationLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseArrayLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, Lensable, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseFixtureLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseMeshLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseNetworkLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseSparseLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseTableLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseCatchAll(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """Catch all class for SetLensDefaultSceneMutationSetLensDefaultSceneBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SetLensDefaultSceneMutation(BaseModel):
    """No documentation found for this operation."""
    set_lens_default_scene: Annotated[SetLensDefaultSceneMutationSetLensDefaultSceneBaseAnnotationLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseArrayLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseFixtureLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseMeshLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseNetworkLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseSparseLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseTableLens, Field(discriminator='typename')] | SetLensDefaultSceneMutationSetLensDefaultSceneBaseCatchAll = Field(alias='setLensDefaultScene')
    "Nominate the scene to open for a lens, and take its thumbnail from. Null clears it. On an unsliced lens this writes its dataset's nomination: the lens is the dataset, looked at whole"

    class Arguments(BaseModel):
        input: SetLensDefaultSceneInput

    class Meta:
        document = 'mutation SetLensDefaultScene($input: SetLensDefaultSceneInput!) {\n  setLensDefaultScene(input: $input) {\n    id\n    kind\n    defaultScene {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n}'
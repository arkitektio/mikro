from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .anchor_state import AnchorState
from .base import _DeferredModel
from .documents import _fragment_AnchorState, _fragment_CtState, _fragment_DeviceState, _fragment_ElementConfig, _fragment_ElementState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrPulseTrain, _fragment_MrState, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RigState
from .window_input import WindowInput

class GetLensAnchorStatesQueryLensBase(_DeferredModel):
    id: ID
    active_anchors: tuple[AnchorState, ...] = Field(alias='activeAnchors')
    "The coordinate anchors inside this selection: an anchor global along an axis, or pinned inside the lens' range on it. Empty for a container kind that carries no anchors (meshes, networks, annotation collections)"
    model_config = ConfigDict(frozen=True)

class GetLensAnchorStatesQueryLensBaseAnnotationLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseArrayLens(GetLensAnchorStatesQueryLensBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseFixtureLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseMeshLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseNetworkLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseSparseLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseTableLens(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseCatchAll(GetLensAnchorStatesQueryLensBase, _DeferredModel):
    """Catch all class for GetLensAnchorStatesQueryLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensAnchorStatesQuery(_DeferredModel):
    """ The anchors inside a lens' selection: global ones and those pinned within it."""
    lens: Annotated[GetLensAnchorStatesQueryLensBaseAnnotationLens | GetLensAnchorStatesQueryLensBaseArrayLens | GetLensAnchorStatesQueryLensBaseFixtureLens | GetLensAnchorStatesQueryLensBaseMeshLens | GetLensAnchorStatesQueryLensBaseNetworkLens | GetLensAnchorStatesQueryLensBaseSparseLens | GetLensAnchorStatesQueryLensBaseTableLens, Field(discriminator='typename')] | GetLensAnchorStatesQueryLensBaseCatchAll
    'Get a single lens of any kind by ID'

    class Arguments(_DeferredModel):
        lens: ID
        within: list[WindowInput] | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_DeviceState, _fragment_ElementState, _fragment_MrPulseTrain, _fragment_PathPiece, _fragment_CtState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrState, _fragment_RigState, _fragment_AnchorState, 'query GetLensAnchorStates($lens: ID!, $within: [WindowInput!]) {\n  lens(id: $lens) {\n    id\n    activeAnchors(within: $within) {\n      ...AnchorState\n      __typename\n    }\n    __typename\n  }\n}'))
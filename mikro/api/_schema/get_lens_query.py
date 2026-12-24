from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .annotation_lens import AnnotationLens
from .array_lens import ArrayLens
from .base import _DeferredModel
from .documents import _fragment_AnnotationLens, _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_MeshLens, _fragment_NetworkLens, _fragment_Slice, _fragment_SparseLens, _fragment_TableLens, _fragment_Window, _fragment_ZarrStore
from .mesh_lens import MeshLens
from .network_lens import NetworkLens
from .sparse_lens import SparseLens
from .table_lens import TableLens

class GetLensQueryLensBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GetLensQueryLensBaseAnnotationLens(AnnotationLens, GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensQueryLensBaseArrayLens(ArrayLens, GetLensQueryLensBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensQueryLensBaseFixtureLens(GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensQueryLensBaseMeshLens(MeshLens, GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensQueryLensBaseNetworkLens(NetworkLens, GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensQueryLensBaseSparseLens(SparseLens, GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensQueryLensBaseTableLens(TableLens, GetLensQueryLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensQueryLensBaseCatchAll(GetLensQueryLensBase, _DeferredModel):
    """Catch all class for GetLensQueryLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensQuery(_DeferredModel):
    """ `lens(id)` answers with whichever kind the id is. The array arm is the full fragment;
 the windowed kinds are theirs."""
    lens: Annotated[GetLensQueryLensBaseAnnotationLens | GetLensQueryLensBaseArrayLens | GetLensQueryLensBaseFixtureLens | GetLensQueryLensBaseMeshLens | GetLensQueryLensBaseNetworkLens | GetLensQueryLensBaseSparseLens | GetLensQueryLensBaseTableLens, Field(discriminator='typename')] | GetLensQueryLensBaseCatchAll
    'Get a single lens of any kind by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_Window, _fragment_ZarrStore, _fragment_AnnotationLens, _fragment_ArrayLens, _fragment_MeshLens, _fragment_NetworkLens, _fragment_SparseLens, _fragment_TableLens, 'query GetLens($id: ID!) {\n  lens(id: $id) {\n    ... on ArrayLens {\n      ...ArrayLens\n    }\n    ... on TableLens {\n      ...TableLens\n    }\n    ... on SparseLens {\n      ...SparseLens\n    }\n    ... on MeshLens {\n      ...MeshLens\n    }\n    ... on NetworkLens {\n      ...NetworkLens\n    }\n    ... on AnnotationLens {\n      ...AnnotationLens\n    }\n    __typename\n  }\n}'))
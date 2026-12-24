from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchNetworkLensesQueryOptionsBase(_DeferredModel):
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchNetworkLensesQueryOptionsBaseAnnotationLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseArrayLens(SearchNetworkLensesQueryOptionsBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseFixtureLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseMeshLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseNetworkLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseSparseLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseTableLens(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseCatchAll(SearchNetworkLensesQueryOptionsBase, _DeferredModel):
    """Catch all class for SearchNetworkLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchNetworkLensesQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchNetworkLensesQueryOptionsBaseAnnotationLens | SearchNetworkLensesQueryOptionsBaseArrayLens | SearchNetworkLensesQueryOptionsBaseFixtureLens | SearchNetworkLensesQueryOptionsBaseMeshLens | SearchNetworkLensesQueryOptionsBaseNetworkLens | SearchNetworkLensesQueryOptionsBaseSparseLens | SearchNetworkLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchNetworkLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchNetworkLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: NETWORK, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'
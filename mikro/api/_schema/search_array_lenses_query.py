from mikro.scalars import RGBAColor
from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput
from .fits_constraint_input import FitsConstraintInput

class SearchArrayLensesQueryOptionsBase(_DeferredModel):
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchArrayLensesQueryOptionsBaseAnnotationLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseArrayLens(SearchArrayLensesQueryOptionsBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    colors: tuple[RGBAColor | None, ...]
    "The default colour of each channel the lens keeps, RGBA, in channel order: a tint, or where a single-hue colormap ends; null for a channel without one (a gradient map, or no default display). The default display is the authority (its dataset's, else what it was derived from). With `scene`, a channel that scene draws takes the colour its layer gives it instead -- a view of the lens, never stored"

class SearchArrayLensesQueryOptionsBaseFixtureLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseMeshLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseNetworkLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseSparseLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseTableLens(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseCatchAll(SearchArrayLensesQueryOptionsBase, _DeferredModel):
    """Catch all class for SearchArrayLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchArrayLensesQuery(_DeferredModel):
    """ What a port's picker asks, one query per lens kind because a port is typed on one kind.
 `$requires` is the port's own constraints, handed on unchanged by the frontend: the
 server keeps only the lenses satisfying them, so a `Volume` port is offered volumes. `$fits` is
 what the agents that could take the form can handle, handed on the same way.
 A row is the lens' `title` (what a layer over it is called, never empty), under its `origin` (its
 container, which a picker says once as a heading: `group`), beside its `detail` (what it selects
 that the name does not say), and `colors`: each kept channel's default colour, for a dot beside it."""
    options: tuple[Annotated[SearchArrayLensesQueryOptionsBaseAnnotationLens | SearchArrayLensesQueryOptionsBaseArrayLens | SearchArrayLensesQueryOptionsBaseFixtureLens | SearchArrayLensesQueryOptionsBaseMeshLens | SearchArrayLensesQueryOptionsBaseNetworkLens | SearchArrayLensesQueryOptionsBaseSparseLens | SearchArrayLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchArrayLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        fits: list[FitsConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchArrayLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $fits: [FitsConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: ARRAY, search: $search, ids: $values, requires: $requires, fits: $fits }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    ... on ArrayLens {\n      colors: displayColors\n    }\n    __typename\n  }\n}'
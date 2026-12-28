from pydantic import BeforeValidator, ConfigDict, Field
from typing import Annotated, Literal
from .array_dataset import ArrayDataset
from .array_dataset_filter import ArrayDatasetFilter
from .array_lens import ArrayLens
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_ArrayDataset, _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_LensPlacement, _fragment_Slice, _fragment_ZarrStore
from .enums import DerivedPick
from .lens_placement import LensPlacement

class PlacedDerivedPairsQueryDerivedPairs(_DeferredModel):
    typename: Literal['DerivedPair'] = Field(alias='__typename', default='DerivedPair', exclude=True)
    source: ArrayDataset
    'The dataset `sources` admitted'
    derived: ArrayDataset
    'What the last step admitted, made from `source`'
    source_lens: ArrayLens | None = Field(default=None, alias='sourceLens')
    'The lens of `source` the first step was computed from -- a channel, a crop, or the whole dataset. Null when that hop was no derivation edge'
    placement: LensPlacement | None = Field(default=None)
    "Where `derived`'s voxels land on `sourceLens` (the whole source when null), composed. Computed per pair: ask only when needed"
    model_config = ConfigDict(frozen=True)

class PlacedDerivedPairsQuery(_DeferredModel):
    """ `DerivedPairs` with each pair's placement on its source lens: computed per pair."""
    derived_pairs: tuple[PlacedDerivedPairsQueryDerivedPairs, ...] = Field(alias='derivedPairs')
    "Pairs of a source dataset and a dataset made from it -- an image and its segmentation, for training. From every dataset `sources` admits, one direct derivation hop per step, each into a dataset that step's filter admits (its app, its task, its segmentation...): the last step's datasets are the pairs. `pick` says what one source with several matches keeps. Refuses rather than cuts a pair short: too many sources or ways is an error"

    class Arguments(_DeferredModel):
        sources: ArrayDatasetFilter
        steps: list[ArrayDatasetFilter]
        pick: Annotated[DerivedPick | None, GraphQLDefault('ALL'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore, _fragment_ArrayDataset, _fragment_ArrayLens, _fragment_LensPlacement, 'query PlacedDerivedPairs($sources: ArrayDatasetFilter!, $steps: [ArrayDatasetFilter!]!, $pick: DerivedPick! = ALL) {\n  derivedPairs(sources: $sources, steps: $steps, pick: $pick) {\n    source {\n      ...ArrayDataset\n      __typename\n    }\n    derived {\n      ...ArrayDataset\n      __typename\n    }\n    sourceLens {\n      ...ArrayLens\n      __typename\n    }\n    placement {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'))
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .enums import PlacementValidity

class AnnotationCollectionIdentifiesInput(_DeferredModel):
    """The fields an ANNOTATION_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, annotation_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetIdentifiesInput(_DeferredModel):
    """The fields a DATASET identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    name: str | None = None
    validity: PlacementValidity | None = None
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionIdentifiesInput(_DeferredModel):
    """The fields a MESH_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NetworkCollectionIdentifiesInput(_DeferredModel):
    """The fields a NETWORK_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['NETWORK_COLLECTION'] = Field(default='NETWORK_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['NETWORK_COLLECTION']"='NETWORK_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, network_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NetworkCollectionNodesIdentifiesInput(_DeferredModel):
    """The fields a NETWORK_COLLECTION_NODES identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['NETWORK_COLLECTION_NODES'] = Field(default='NETWORK_COLLECTION_NODES')
    network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['NETWORK_COLLECTION_NODES']"='NETWORK_COLLECTION_NODES', network_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableIdentifiesInput(_DeferredModel):
    """The fields a TABLE identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    table: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', table: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
IdentificationInput = Annotated[AnnotationCollectionIdentifiesInput | DatasetIdentifiesInput | MeshCollectionIdentifiesInput | NetworkCollectionIdentifiesInput | NetworkCollectionNodesIdentifiesInput | TableIdentifiesInput, Field(discriminator='kind')]
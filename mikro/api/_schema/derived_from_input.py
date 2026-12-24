from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _signature_only
from .enums import ValueRelation
from .transform_input import TransformInput

class AnnotationCollectionDerivedFromInput(BaseModel):
    """The fields an ANNOTATION_COLLECTION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')
    labels: tuple['ShapeLabelInput', ...] | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, annotation_collection: 'IDCoercible', labels: 'Iterable[ShapeLabelInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationDerivedFromInput(BaseModel):
    """The fields an ANNOTATION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['ANNOTATION'] = Field(default='ANNOTATION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    annotation: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION']"='ANNOTATION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, annotation: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateSystemDerivedFromInput(BaseModel):
    """The fields a COORDINATE_SYSTEM derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['COORDINATE_SYSTEM'] = Field(default='COORDINATE_SYSTEM')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COORDINATE_SYSTEM']"='COORDINATE_SYSTEM', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, coordinate_system: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetDerivedFromInput(BaseModel):
    """The fields a DATASET derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensDerivedFromInput(BaseModel):
    """The fields a LENS derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    lens: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionDerivedFromInput(BaseModel):
    """The fields a MESH_COLLECTION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshObjectDerivedFromInput(BaseModel):
    """The fields a MESH_OBJECT derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['MESH_OBJECT'] = Field(default='MESH_OBJECT')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')
    mesh_object: int = Field(validation_alias=AliasChoices('mesh_object', 'meshObject'), serialization_alias='meshObject')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_OBJECT']"='MESH_OBJECT', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, mesh_collection: 'IDCoercible', mesh_object: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableDatasetDerivedFromInput(BaseModel):
    """The fields a TABLE_DATASET derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['TABLE_DATASET'] = Field(default='TABLE_DATASET')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    table_dataset: ID = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE_DATASET']"='TABLE_DATASET', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, table_dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
DerivedFromInput = Annotated[AnnotationCollectionDerivedFromInput | AnnotationDerivedFromInput | CoordinateSystemDerivedFromInput | DatasetDerivedFromInput | LensDerivedFromInput | MeshCollectionDerivedFromInput | MeshObjectDerivedFromInput | TableDatasetDerivedFromInput, Field(discriminator='kind')]

class ShapeLabelInput(BaseModel):
    """One shape and the label value it became"""
    annotation: ID = Field(description='The shape, of the collection the entry names')
    label: int = Field(description='The value its voxels carry in the derived data; positive, 0 being background')

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible', label: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
AnnotationCollectionDerivedFromInput.model_rebuild()
AnnotationDerivedFromInput.model_rebuild()
CoordinateSystemDerivedFromInput.model_rebuild()
DatasetDerivedFromInput.model_rebuild()
LensDerivedFromInput.model_rebuild()
MeshCollectionDerivedFromInput.model_rebuild()
MeshObjectDerivedFromInput.model_rebuild()
TableDatasetDerivedFromInput.model_rebuild()
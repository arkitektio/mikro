from collections.abc import Iterable
from mikro.scalars import FileLike, ImageFileCoercible
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .documents import _fragment_BigFileStore, _fragment_File
from .enums import ValueRelation
from .file import File

class AnnotationCollectionExportOfInput(_DeferredModel):
    """The fields an ANNOTATION_COLLECTION export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, annotation_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetExportOfInput(_DeferredModel):
    """The fields a DATASET export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionExportOfInput(_DeferredModel):
    """The fields a MESH_COLLECTION export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableDatasetExportOfInput(_DeferredModel):
    """The fields a TABLE_DATASET export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['TABLE_DATASET'] = Field(default='TABLE_DATASET')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    table_dataset: ID = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE_DATASET']"='TABLE_DATASET', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, table_dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
ExportOfInput = Annotated[AnnotationCollectionExportOfInput | DatasetExportOfInput | MeshCollectionExportOfInput | TableDatasetExportOfInput, Field(discriminator='kind')]

class FromFileLike(_DeferredModel):
    """Input for creating a file record from an uploaded big-file store"""
    file: FileLike = Field(description='The uploaded big-file store to create the file from')
    file_name: str = Field(validation_alias=AliasChoices('file_name', 'fileName'), serialization_alias='fileName', description='The name of the file')
    folder: ID | None = Field(default=None, description='The ID of the folder to put the file in (defaults to the current default folder)')
    export_of: tuple[ExportOfInput, ...] | None = Field(validation_alias=AliasChoices('export_of', 'exportOf'), serialization_alias='exportOf', default=None, description='The containers this file was written from')

    @_signature_only
    def __init__(self, *, file: 'ImageFileCoercible', file_name: 'str', folder: 'IDCoercible | None'=None, export_of: 'Iterable[ExportOfInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FromFileLikeMutation(_DeferredModel):
    """No documentation found for this operation."""
    from_file_like: File = Field(alias='fromFileLike')
    'Create a file from file-like data'

    class Arguments(_DeferredModel):
        input: FromFileLike

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, _fragment_File, 'mutation FromFileLike($input: FromFileLike!) {\n  fromFileLike(input: $input) {\n    ...File\n    __typename\n  }\n}'))
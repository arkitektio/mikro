"""The derivation entries of a label map whose values are shapes."""

from collections.abc import Sequence

from rath.scalars import ID
from rath.turms.utils import get_attributes_or_error

from mikro.api.schema import (
    AnnotationCollectionDerivedFromInput,
    ShapeLabelInput,
    ValueRelation,
)


def labelled_by(shapes: Sequence[object]) -> list[AnnotationCollectionDerivedFromInput]:
    """Label ``i + 1`` is ``shapes[i]``: one CATEGORIZED entry per collection, however many shapes.

    Each shape needs its ``collection`` (the ``Annotation`` fragment has it).
    Read back with ``dataset.shape_labels()``; found with ``derived(labelled_by=...)``.
    """
    labels: dict[str, list[ShapeLabelInput]] = {}
    for label, shape in enumerate(shapes, start=1):
        collection = str(get_attributes_or_error(shape, "collection.id"))
        labels.setdefault(collection, []).append(
            ShapeLabelInput(
                annotation=ID(str(get_attributes_or_error(shape, "id"))), label=label
            )
        )
    return [
        AnnotationCollectionDerivedFromInput(
            annotation_collection=collection,
            value_relation=ValueRelation.CATEGORIZED,
            labels=tuple(entries),
        )
        for collection, entries in labels.items()
    ]

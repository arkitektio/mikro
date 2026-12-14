"""Widgets for an action's mikro arguments, beyond the plain search each structure ships with.

    from mikro.arkitekt.widgets import lenses_related_to

    @app.action
    def straighten_path(
        path: PathAnnotation,
        lens: Annotated[Volume, lenses_related_to("path")],
    ): ...

``mikro.arkitekt`` imports ``arkitekt_spec`` at module level, like the rest of
this subpackage, so it is not exported from ``mikro/__init__.py``.
"""

import re

from arkitekt_spec.actions import AssignWidgetInput
from arkitekt_spec.declare.widgets import StructurePicker
from arkitekt_spec.scalars import RESERVED_SEARCH_VARIABLES

from mikro.api.schema import AnnotationLensRelation, LensKind

_NAME = re.compile(r"^[_A-Za-z][_0-9A-Za-z]*$")

# The pickers of `graphql/queries/{lens,annotation}.graphql`, narrowed by `relatedTo` with
# one more variable named after the app's own argument -- hence text, not a document.
# The variable is nullable: until the other argument is chosen it narrows nothing.
_LENSES = """
query SearchRelatedLenses(
  $search: String
  $values: [ID!]
  $requires: [DescriptorConstraintInput!]
  $%(argument)s: ID
  $limit: Int
  $offset: Int = 0
) {
  options: lenses(
    filters: { kind: %(kind)s, search: $search, ids: $values, requires: $requires, relatedTo: { annotation: $%(argument)s, relation: %(relation)s }%(cropped)s }
    pagination: { limit: $limit, offset: $offset }
  ) {
    value: id
    label: title
    description: detail
    group: origin
    ... on ArrayLens {
      colors: displayColors
    }
  }
}
"""

_ANNOTATIONS = """
query SearchRelatedAnnotations(
  $search: String
  $values: [ID!]
  $requires: [DescriptorConstraintInput!]
  $%(argument)s: ID
  $limit: Int
  $offset: Int = 0
) {
  options: annotations(
    filters: { search: $search, ids: $values, requires: $requires, relatedTo: { lens: $%(argument)s, relation: %(relation)s } }
    pagination: { limit: $limit, offset: $offset }
  ) {
    value: id
    label: name
  }
}
"""


_MEASURED_WITH = """
query SearchLensesMeasuredWith(
  $search: String
  $values: [ID!]
  $requires: [DescriptorConstraintInput!]
  $%(argument)s: ID
  $limit: Int
  $offset: Int = 0
) {
  options: lenses(
    filters: { kind: ARRAY, search: $search, ids: $values, requires: $requires, measuredWith: $%(argument)s }
    pagination: { limit: $limit, offset: $offset }
  ) {
    value: id
    label: title
    description: detail
    group: origin
  }
}
"""


def _checked(widget: str, argument: str) -> str:
    if not _NAME.match(argument) or argument in RESERVED_SEARCH_VARIABLES:
        raise ValueError(
            f"{widget}({argument!r}): name the other argument of the action. It becomes a variable of the "
            f"search, so it must be a plain name and none of {sorted(RESERVED_SEARCH_VARIABLES)}."
        )
    return argument


def related_lenses_query(
    argument: str,
    relation: AnnotationLensRelation = AnnotationLensRelation.OVERLAPS,
    kind: LensKind = LensKind.ARRAY,
    cropped: bool | None = None,
) -> str:
    """The query behind :func:`lenses_related_to`."""
    return _LENSES % {
        "argument": _checked("lenses_related_to", argument),
        "relation": getattr(relation, "value", relation),
        "kind": getattr(kind, "value", kind),
        "cropped": "" if cropped is None else f", cropped: {str(cropped).lower()}",
    }


def related_annotations_query(
    argument: str,
    relation: AnnotationLensRelation = AnnotationLensRelation.OVERLAPS,
) -> str:
    """The query behind :func:`annotations_related_to`."""
    return _ANNOTATIONS % {
        "argument": _checked("annotations_related_to", argument),
        "relation": getattr(relation, "value", relation),
    }


def lenses_related_to(
    argument: str,
    relation: AnnotationLensRelation = AnnotationLensRelation.OVERLAPS,
    *,
    kind: LensKind = LensKind.ARRAY,
    cropped: bool | None = None,
) -> AssignWidgetInput:
    """A lens argument picked after the annotation argument `argument`, narrowed by `relation`.

    Until the annotation is chosen every lens the type accepts is offered, and the user
    can lift the narrowing. ``cropped=False`` leaves out the crops (lenses narrowing a
    SPACE axis), ``True`` offers only them.
    """
    return StructurePicker(
        related_lenses_query(argument, relation, kind, cropped), "mikro", [argument]
    )


def annotations_related_to(
    argument: str,
    relation: AnnotationLensRelation = AnnotationLensRelation.OVERLAPS,
) -> AssignWidgetInput:
    """An annotation argument picked after the lens argument `argument`, narrowed by `relation`."""
    return StructurePicker(
        related_annotations_query(argument, relation), "mikro", [argument]
    )


def measured_with_query(argument: str) -> str:
    """The query behind :func:`measured_with`."""
    return _MEASURED_WITH % {"argument": _checked("measured_with", argument)}


def measured_with(argument: str) -> AssignWidgetInput:
    """A lens argument picked after the lens argument `argument`: the data that measured the
    same specimen in the same session, such as the other contrasts of one MRI session.

    Until `argument` is chosen every lens the type accepts is offered.
    """
    return StructurePicker(measured_with_query(argument), "mikro", [argument])

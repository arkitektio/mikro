"""mikro: the image and dataset client for arkitekt."""

import logging

from kanne.scalars import Unit

from .boxes import box, create_box_table, crop, label_boxes
from .checks import ArrayDeclarationError, SparseDeclarationError, TableDeclarationError
from .hierarchy import ancestors, subtree
from .inputs.spaces import create_space, space_2d, space_3d, timelapse_3d
from .io.chunking import ChunkLayout
from .mikro import Mikro, MikroReader
from .pyramid import axes_for, build_pyramid, canonical, dataset_arrays, scales_from
from .sourced import SourcedArray
from .vocabulary import (
    AxisSelection,
    AxisTypeName,
    Calibration,
    ColumnRoleName,
    Reduction,
    TransformKind,
    default_axis_type,
    duckdb_type,
)

logger = logging.getLogger(__name__)

__all__ = [
    "SourcedArray",
    "Mikro",
    "MikroReader",
    "ancestors",
    "box",
    "create_box_table",
    "crop",
    "label_boxes",
    "subtree",
    "axes_for",
    "build_pyramid",
    "canonical",
    "dataset_arrays",
    "scales_from",
    "create_space",
    "space_2d",
    "space_3d",
    "timelapse_3d",
    "ChunkLayout",
    # The declaration a caller writes against is the generated input; what lives
    # here is the refusal each create path can raise before its bytes move.
    "ArrayDeclarationError",
    "SparseDeclarationError",
    "TableDeclarationError",
    # The vocabularies a caller writes against. `ChannelSpec` is deliberately not
    # here: `inputs.render` imports the generated schema at module level, and
    # pulling that into every `import mikro` is what `pyramid` and `spaces` avoid
    # with function-local imports. Reach for `from mikro.inputs.render import ...`.
    "AxisSelection",
    "AxisTypeName",
    "Calibration",
    "ColumnRoleName",
    "Reduction",
    "Unit",
    "TransformKind",
    "default_axis_type",
    "duckdb_type",
]

# Marks every type mikro sends by id, so an app using `Mikro` finds them.
from .arkitekt import structures as _structures  # noqa: E402, F401

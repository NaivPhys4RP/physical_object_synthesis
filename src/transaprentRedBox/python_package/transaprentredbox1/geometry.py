from ._runtime.types import Mesh, Shape
from ._assets import MESH_DATA, USD_LAYER
from .aesthetics import AESTHETICS
from .structural import STRUCTURAL

ROOT_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.028,
 'outer_top_radius': 0.036,
 'inner_bottom_radius': 0.0272,
 'inner_top_radius': 0.0352,
 'height': 0.078,
 'segments': 64,
 'rings': 16},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['root']),
    aesthetics=AESTHETICS['root'],
    structural=STRUCTURAL['root'],
)

BASE_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.028,
 'outer_top_radius': 0.0281,
 'height': 0.0012,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['base']),
    aesthetics=AESTHETICS['base'],
    structural=STRUCTURAL['base'],
)

RIM_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.0365,
 'outer_top_radius': 0.037,
 'inner_bottom_radius': 0.0345,
 'inner_top_radius': 0.0352,
 'height': 0.01,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.068, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['rim']),
    aesthetics=AESTHETICS['rim'],
    structural=STRUCTURAL['rim'],
)

COVER_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.039,
 'outer_top_radius': 0.039,
 'inner_bottom_radius': 0.0373,
 'inner_top_radius': 0.0373,
 'height': 0.012,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.068, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['cover']),
    aesthetics=AESTHETICS['cover'],
    structural=STRUCTURAL['cover'],
)

COVER_TOP_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.039,
 'outer_top_radius': 0.0385,
 'height': 0.002,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.08, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['cover_top']),
    aesthetics=AESTHETICS['cover_top'],
    structural=STRUCTURAL['cover_top'],
)

SHAPES = {
    'root': ROOT_SHAPE,
    'base': BASE_SHAPE,
    'rim': RIM_SHAPE,
    'cover': COVER_SHAPE,
    'cover_top': COVER_TOP_SHAPE,
}


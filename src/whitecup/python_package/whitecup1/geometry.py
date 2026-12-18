from ._runtime.types import Mesh, Shape
from ._assets import MESH_DATA, USD_LAYER
from .aesthetics import AESTHETICS
from .structural import STRUCTURAL

ROOT_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.031,
 'outer_top_radius': 0.05,
 'inner_bottom_radius': 0.027,
 'inner_top_radius': 0.047,
 'height': 0.12,
 'segments': 64,
 'rings': 16},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['root']),
    aesthetics=AESTHETICS['root'],
    structural=STRUCTURAL['root'],
)

BASE_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.031,
 'outer_top_radius': 0.0318,
 'height': 0.006,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['base']),
    aesthetics=AESTHETICS['base'],
    structural=STRUCTURAL['base'],
)

SIDE_ARC_SHAPE = Shape(
    primitive='torus_closed_shape',
    dimensions={'major_radius': 0.038,
 'minor_radius': 0.01,
 'arc_degrees': 180,
 'major_segments': 64,
 'minor_segments': 32},
    transform={'pos_x': 0.03900000000019393,
 'pos_y': 4.218847493575595e-18,
 'pos_z': 0.068,
 'roll': -1.5707963267999998,
 'pitch': 1.5707963267897935,
 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['side_arc']),
    aesthetics=AESTHETICS['side_arc'],
    structural=STRUCTURAL['side_arc'],
)

SHAPES = {
    'root': ROOT_SHAPE,
    'base': BASE_SHAPE,
    'side_arc': SIDE_ARC_SHAPE,
}


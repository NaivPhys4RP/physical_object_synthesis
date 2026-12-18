from ._runtime.types import Mesh, Shape
from ._assets import MESH_DATA, USD_LAYER
from .aesthetics import AESTHETICS
from .structural import STRUCTURAL

ROOT_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.0145,
 'outer_top_radius': 0.0145,
 'inner_bottom_radius': 0.013,
 'inner_top_radius': 0.013,
 'height': 0.125,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['root']),
    aesthetics=AESTHETICS['root'],
    structural=STRUCTURAL['root'],
)

OUTLET_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.0145,
 'outer_top_radius': 0.0035,
 'inner_bottom_radius': 0.013,
 'inner_top_radius': 0.002,
 'height': 0.01,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0,
 'pos_y': 0.0,
 'pos_z': 0.0,
 'roll': -3.141592653579586,
 'pitch': 0.0,
 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['outlet']),
    aesthetics=AESTHETICS['outlet'],
    structural=STRUCTURAL['outlet'],
)

SIDE_TABS_SHAPE = Shape(
    primitive='rounded_box_closed_shape',
    dimensions={'width': 0.012,
 'depth': 0.018,
 'height': 0.0025,
 'corner_radius': 0.001,
 'segments': 8},
    transform={'pos_x': -0.019, 'pos_y': 0.0, 'pos_z': 0.123, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['side_tabs']),
    aesthetics=AESTHETICS['side_tabs'],
    structural=STRUCTURAL['side_tabs'],
)

SIDE_TABS__1_SHAPE = Shape(
    primitive='rounded_box_closed_shape',
    dimensions={'width': 0.012,
 'depth': 0.018,
 'height': 0.0025,
 'corner_radius': 0.001,
 'segments': 8},
    transform={'pos_x': 0.019000000000000003,
 'pos_y': 0.0,
 'pos_z': 0.123,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['side_tabs__1']),
    aesthetics=AESTHETICS['side_tabs__1'],
    structural=STRUCTURAL['side_tabs__1'],
)

SLIDING_DISK_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.0129,
 'outer_top_radius': 0.0129,
 'height': 0.004,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.001, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['sliding_disk']),
    aesthetics=AESTHETICS['sliding_disk'],
    structural=STRUCTURAL['sliding_disk'],
)

LONG_WEB_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.023, 'depth': 0.0018, 'height': 0.139},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.005, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['long_web']),
    aesthetics=AESTHETICS['long_web'],
    structural=STRUCTURAL['long_web'],
)

CROSS_WEB_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0018, 'depth': 0.023, 'height': 0.139},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.005, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['cross_web']),
    aesthetics=AESTHETICS['cross_web'],
    structural=STRUCTURAL['cross_web'],
)

END_PLATE_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.0175,
 'outer_top_radius': 0.0175,
 'height': 0.0025,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.144, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['end_plate']),
    aesthetics=AESTHETICS['end_plate'],
    structural=STRUCTURAL['end_plate'],
)

SHAPES = {
    'root': ROOT_SHAPE,
    'outlet': OUTLET_SHAPE,
    'side_tabs': SIDE_TABS_SHAPE,
    'side_tabs__1': SIDE_TABS__1_SHAPE,
    'sliding_disk': SLIDING_DISK_SHAPE,
    'long_web': LONG_WEB_SHAPE,
    'cross_web': CROSS_WEB_SHAPE,
    'end_plate': END_PLATE_SHAPE,
}


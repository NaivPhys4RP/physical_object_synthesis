from ._runtime.types import Mesh, Shape
from ._assets import MESH_DATA, USD_LAYER
from .aesthetics import AESTHETICS
from .structural import STRUCTURAL

ROOT_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.014,
 'outer_top_radius': 0.014,
 'inner_bottom_radius': 0.012,
 'inner_top_radius': 0.012,
 'height': 0.12,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.0, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['root']),
    aesthetics=AESTHETICS['root'],
    structural=STRUCTURAL['root'],
)

END_TUBE_SHAPE = Shape(
    primitive='conical_hollow_shape',
    dimensions={'outer_bottom_radius': 0.014,
 'outer_top_radius': 0.004,
 'inner_bottom_radius': 0.012,
 'inner_top_radius': 0.002,
 'height': 0.016,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0,
 'pos_y': 0.0,
 'pos_z': 0.0,
 'roll': -3.1415923071795864,
 'pitch': 0.0,
 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['end_tube']),
    aesthetics=AESTHETICS['end_tube'],
    structural=STRUCTURAL['end_tube'],
)

SIDE_FLANGE_SHAPE = Shape(
    primitive='rounded_box_closed_shape',
    dimensions={'width': 0.022, 'depth': 0.016, 'height': 0.003, 'corner_radius': 0.001, 'segments': 8},
    transform={'pos_x': -0.017, 'pos_y': 0.0, 'pos_z': 0.117, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['side_flange']),
    aesthetics=AESTHETICS['side_flange'],
    structural=STRUCTURAL['side_flange'],
)

SIDE_FLANGE__1_SHAPE = Shape(
    primitive='rounded_box_closed_shape',
    dimensions={'width': 0.022, 'depth': 0.016, 'height': 0.003, 'corner_radius': 0.001, 'segments': 8},
    transform={'pos_x': 0.017, 'pos_y': 0.0, 'pos_z': 0.117, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['side_flange__1']),
    aesthetics=AESTHETICS['side_flange__1'],
    structural=STRUCTURAL['side_flange__1'],
)

SLIDING_DISK_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.0117,
 'outer_top_radius': 0.0117,
 'height': 0.005,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.002, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['sliding_disk']),
    aesthetics=AESTHETICS['sliding_disk'],
    structural=STRUCTURAL['sliding_disk'],
)

SLIDING_WEB_A_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.019, 'depth': 0.0025, 'height': 0.139},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.007, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['sliding_web_a']),
    aesthetics=AESTHETICS['sliding_web_a'],
    structural=STRUCTURAL['sliding_web_a'],
)

SLIDING_WEB_B_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0025, 'depth': 0.019, 'height': 0.139},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.007, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['sliding_web_b']),
    aesthetics=AESTHETICS['sliding_web_b'],
    structural=STRUCTURAL['sliding_web_b'],
)

TOP_DISK_SHAPE = Shape(
    primitive='conical_closed_shape',
    dimensions={'outer_bottom_radius': 0.016,
 'outer_top_radius': 0.016,
 'height': 0.003,
 'segments': 64,
 'rings': 8},
    transform={'pos_x': 0.0, 'pos_y': 0.0, 'pos_z': 0.146, 'roll': 0.0, 'pitch': 0.0, 'yaw': 0.0},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['top_disk']),
    aesthetics=AESTHETICS['top_disk'],
    structural=STRUCTURAL['top_disk'],
)

FINE_MARKS_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.007,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks']),
    aesthetics=AESTHETICS['fine_marks'],
    structural=STRUCTURAL['fine_marks'],
)

FINE_MARKS__1_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0105,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__1']),
    aesthetics=AESTHETICS['fine_marks__1'],
    structural=STRUCTURAL['fine_marks__1'],
)

FINE_MARKS__2_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.014,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__2']),
    aesthetics=AESTHETICS['fine_marks__2'],
    structural=STRUCTURAL['fine_marks__2'],
)

FINE_MARKS__3_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0175,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__3']),
    aesthetics=AESTHETICS['fine_marks__3'],
    structural=STRUCTURAL['fine_marks__3'],
)

FINE_MARKS__4_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.021,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__4']),
    aesthetics=AESTHETICS['fine_marks__4'],
    structural=STRUCTURAL['fine_marks__4'],
)

FINE_MARKS__5_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0245,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__5']),
    aesthetics=AESTHETICS['fine_marks__5'],
    structural=STRUCTURAL['fine_marks__5'],
)

FINE_MARKS__6_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.028,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__6']),
    aesthetics=AESTHETICS['fine_marks__6'],
    structural=STRUCTURAL['fine_marks__6'],
)

FINE_MARKS__7_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0315,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__7']),
    aesthetics=AESTHETICS['fine_marks__7'],
    structural=STRUCTURAL['fine_marks__7'],
)

FINE_MARKS__8_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.035,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__8']),
    aesthetics=AESTHETICS['fine_marks__8'],
    structural=STRUCTURAL['fine_marks__8'],
)

FINE_MARKS__9_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0385,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__9']),
    aesthetics=AESTHETICS['fine_marks__9'],
    structural=STRUCTURAL['fine_marks__9'],
)

FINE_MARKS__10_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.042,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__10']),
    aesthetics=AESTHETICS['fine_marks__10'],
    structural=STRUCTURAL['fine_marks__10'],
)

FINE_MARKS__11_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0455,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__11']),
    aesthetics=AESTHETICS['fine_marks__11'],
    structural=STRUCTURAL['fine_marks__11'],
)

FINE_MARKS__12_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.049,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__12']),
    aesthetics=AESTHETICS['fine_marks__12'],
    structural=STRUCTURAL['fine_marks__12'],
)

FINE_MARKS__13_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0525,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__13']),
    aesthetics=AESTHETICS['fine_marks__13'],
    structural=STRUCTURAL['fine_marks__13'],
)

FINE_MARKS__14_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.056,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__14']),
    aesthetics=AESTHETICS['fine_marks__14'],
    structural=STRUCTURAL['fine_marks__14'],
)

FINE_MARKS__15_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.059500000000000004,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__15']),
    aesthetics=AESTHETICS['fine_marks__15'],
    structural=STRUCTURAL['fine_marks__15'],
)

FINE_MARKS__16_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.063,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__16']),
    aesthetics=AESTHETICS['fine_marks__16'],
    structural=STRUCTURAL['fine_marks__16'],
)

FINE_MARKS__17_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0665,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__17']),
    aesthetics=AESTHETICS['fine_marks__17'],
    structural=STRUCTURAL['fine_marks__17'],
)

FINE_MARKS__18_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.07,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__18']),
    aesthetics=AESTHETICS['fine_marks__18'],
    structural=STRUCTURAL['fine_marks__18'],
)

FINE_MARKS__19_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.07350000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__19']),
    aesthetics=AESTHETICS['fine_marks__19'],
    structural=STRUCTURAL['fine_marks__19'],
)

FINE_MARKS__20_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.07700000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__20']),
    aesthetics=AESTHETICS['fine_marks__20'],
    structural=STRUCTURAL['fine_marks__20'],
)

FINE_MARKS__21_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.08050000000000002,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__21']),
    aesthetics=AESTHETICS['fine_marks__21'],
    structural=STRUCTURAL['fine_marks__21'],
)

FINE_MARKS__22_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.084,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__22']),
    aesthetics=AESTHETICS['fine_marks__22'],
    structural=STRUCTURAL['fine_marks__22'],
)

FINE_MARKS__23_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.08750000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__23']),
    aesthetics=AESTHETICS['fine_marks__23'],
    structural=STRUCTURAL['fine_marks__23'],
)

FINE_MARKS__24_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.09100000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__24']),
    aesthetics=AESTHETICS['fine_marks__24'],
    structural=STRUCTURAL['fine_marks__24'],
)

FINE_MARKS__25_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.0945,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__25']),
    aesthetics=AESTHETICS['fine_marks__25'],
    structural=STRUCTURAL['fine_marks__25'],
)

FINE_MARKS__26_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.098,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__26']),
    aesthetics=AESTHETICS['fine_marks__26'],
    structural=STRUCTURAL['fine_marks__26'],
)

FINE_MARKS__27_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.1015,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__27']),
    aesthetics=AESTHETICS['fine_marks__27'],
    structural=STRUCTURAL['fine_marks__27'],
)

FINE_MARKS__28_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.0045, 'depth': 0.00025, 'height': 0.00055},
    transform={'pos_x': 0.004,
 'pos_y': -0.0138,
 'pos_z': 0.10500000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.29},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['fine_marks__28']),
    aesthetics=AESTHETICS['fine_marks__28'],
    structural=STRUCTURAL['fine_marks__28'],
)

MAJOR_MARKS_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.007,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks']),
    aesthetics=AESTHETICS['major_marks'],
    structural=STRUCTURAL['major_marks'],
)

MAJOR_MARKS__1_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.0245,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks__1']),
    aesthetics=AESTHETICS['major_marks__1'],
    structural=STRUCTURAL['major_marks__1'],
)

MAJOR_MARKS__2_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.042,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks__2']),
    aesthetics=AESTHETICS['major_marks__2'],
    structural=STRUCTURAL['major_marks__2'],
)

MAJOR_MARKS__3_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.059500000000000004,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks__3']),
    aesthetics=AESTHETICS['major_marks__3'],
    structural=STRUCTURAL['major_marks__3'],
)

MAJOR_MARKS__4_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.07700000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks__4']),
    aesthetics=AESTHETICS['major_marks__4'],
    structural=STRUCTURAL['major_marks__4'],
)

MAJOR_MARKS__5_SHAPE = Shape(
    primitive='cuboid_closed_shape',
    dimensions={'width': 0.01, 'depth': 0.00025, 'height': 0.00065},
    transform={'pos_x': 0.0015,
 'pos_y': -0.0141,
 'pos_z': 0.09450000000000001,
 'roll': 0.0,
 'pitch': 0.0,
 'yaw': 0.1},
    meshes=tuple(Mesh(**data) for data in MESH_DATA['major_marks__5']),
    aesthetics=AESTHETICS['major_marks__5'],
    structural=STRUCTURAL['major_marks__5'],
)

SHAPES = {
    'root': ROOT_SHAPE,
    'end_tube': END_TUBE_SHAPE,
    'side_flange': SIDE_FLANGE_SHAPE,
    'side_flange__1': SIDE_FLANGE__1_SHAPE,
    'sliding_disk': SLIDING_DISK_SHAPE,
    'sliding_web_a': SLIDING_WEB_A_SHAPE,
    'sliding_web_b': SLIDING_WEB_B_SHAPE,
    'top_disk': TOP_DISK_SHAPE,
    'fine_marks': FINE_MARKS_SHAPE,
    'fine_marks__1': FINE_MARKS__1_SHAPE,
    'fine_marks__2': FINE_MARKS__2_SHAPE,
    'fine_marks__3': FINE_MARKS__3_SHAPE,
    'fine_marks__4': FINE_MARKS__4_SHAPE,
    'fine_marks__5': FINE_MARKS__5_SHAPE,
    'fine_marks__6': FINE_MARKS__6_SHAPE,
    'fine_marks__7': FINE_MARKS__7_SHAPE,
    'fine_marks__8': FINE_MARKS__8_SHAPE,
    'fine_marks__9': FINE_MARKS__9_SHAPE,
    'fine_marks__10': FINE_MARKS__10_SHAPE,
    'fine_marks__11': FINE_MARKS__11_SHAPE,
    'fine_marks__12': FINE_MARKS__12_SHAPE,
    'fine_marks__13': FINE_MARKS__13_SHAPE,
    'fine_marks__14': FINE_MARKS__14_SHAPE,
    'fine_marks__15': FINE_MARKS__15_SHAPE,
    'fine_marks__16': FINE_MARKS__16_SHAPE,
    'fine_marks__17': FINE_MARKS__17_SHAPE,
    'fine_marks__18': FINE_MARKS__18_SHAPE,
    'fine_marks__19': FINE_MARKS__19_SHAPE,
    'fine_marks__20': FINE_MARKS__20_SHAPE,
    'fine_marks__21': FINE_MARKS__21_SHAPE,
    'fine_marks__22': FINE_MARKS__22_SHAPE,
    'fine_marks__23': FINE_MARKS__23_SHAPE,
    'fine_marks__24': FINE_MARKS__24_SHAPE,
    'fine_marks__25': FINE_MARKS__25_SHAPE,
    'fine_marks__26': FINE_MARKS__26_SHAPE,
    'fine_marks__27': FINE_MARKS__27_SHAPE,
    'fine_marks__28': FINE_MARKS__28_SHAPE,
    'major_marks': MAJOR_MARKS_SHAPE,
    'major_marks__1': MAJOR_MARKS__1_SHAPE,
    'major_marks__2': MAJOR_MARKS__2_SHAPE,
    'major_marks__3': MAJOR_MARKS__3_SHAPE,
    'major_marks__4': MAJOR_MARKS__4_SHAPE,
    'major_marks__5': MAJOR_MARKS__5_SHAPE,
}


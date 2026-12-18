from ._runtime.types import Link, Part

OBJECT_ID = 'object_1'
SOURCE = {'id': 'object_1',
 'pose': {'pos_x': 0,
          'pos_y': 0,
          'pos_z': 0.016,
          'roll': -1.570796,
          'pitch': 0,
          'yaw': 0},
 'placement': 'estimated',
 'evidence': [1, 2, 3],
 'notes': 'Frame uses X toward image right, Y toward image top, and Z above the flat '
          'surface. The elongated axis lies approximately along Y, parallel to the '
          'surface. Origin is beneath the root base. Proposed rotation places the blue '
          'markings upward; image 3 shows a different axial rotation. Internal '
          'extension varies across images; supplied joints are preserved. Height is '
          'estimated from supplied geometry.',
 'assembly': {'version': 'articulated_v1',
              'parts': [{'id': 'root',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.014,
                                        'outer_top_radius': 0.014,
                                        'inner_bottom_radius': 0.012,
                                        'inner_top_radius': 0.012,
                                        'height': 0.12,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [213, 216, 208]},
                         'opacity': 0.3,
                         'parent': '',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'end_tube',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.014,
                                        'outer_top_radius': 0.004,
                                        'inner_bottom_radius': 0.012,
                                        'inner_top_radius': 0.002,
                                        'height': 0.016,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [219, 221, 213]},
                         'opacity': 0.5,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0,
                                           'roll': 3.141593,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'side_flange',
                         'primitive': 'rounded_box_closed_shape',
                         'dimensions': {'width': 0.022,
                                        'depth': 0.016,
                                        'height': 0.003,
                                        'corner_radius': 0.001,
                                        'segments': 8},
                         'color': {'space': 'sRGB', 'rgb': [217, 219, 211]},
                         'opacity': 0.55,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': -0.017,
                                           'pos_y': 0,
                                           'pos_z': 0.117,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 2,
                                    'step': {'pos_x': 0.034,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'sliding_disk',
                         'primitive': 'conical_closed_shape',
                         'dimensions': {'outer_bottom_radius': 0.0117,
                                        'outer_top_radius': 0.0117,
                                        'height': 0.005,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [224, 225, 217]},
                         'opacity': 0.8,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.002,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'prismatic',
                                   'axis': [0, 0, 1],
                                   'lower': 0,
                                   'upper': 0.106,
                                   'reference': 0}},
                        {'id': 'sliding_web_a',
                         'primitive': 'cuboid_closed_shape',
                         'dimensions': {'width': 0.019,
                                        'depth': 0.0025,
                                        'height': 0.139},
                         'color': {'space': 'sRGB', 'rgb': [227, 228, 220]},
                         'opacity': 0.65,
                         'parent': 'sliding_disk',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.005,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'sliding_web_b',
                         'primitive': 'cuboid_closed_shape',
                         'dimensions': {'width': 0.0025,
                                        'depth': 0.019,
                                        'height': 0.139},
                         'color': {'space': 'sRGB', 'rgb': [227, 228, 220]},
                         'opacity': 0.65,
                         'parent': 'sliding_disk',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.005,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'top_disk',
                         'primitive': 'conical_closed_shape',
                         'dimensions': {'outer_bottom_radius': 0.016,
                                        'outer_top_radius': 0.016,
                                        'height': 0.003,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [225, 226, 218]},
                         'opacity': 0.7,
                         'parent': 'sliding_disk',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.144,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 1,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'fine_marks',
                         'primitive': 'cuboid_closed_shape',
                         'dimensions': {'width': 0.0045,
                                        'depth': 0.00025,
                                        'height': 0.00055},
                         'color': {'space': 'sRGB', 'rgb': [0, 112, 149]},
                         'opacity': 1,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': 0.004,
                                           'pos_y': -0.0138,
                                           'pos_z': 0.007,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0.29},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 29,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0.0035,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}},
                        {'id': 'major_marks',
                         'primitive': 'cuboid_closed_shape',
                         'dimensions': {'width': 0.01,
                                        'depth': 0.00025,
                                        'height': 0.00065},
                         'color': {'space': 'sRGB', 'rgb': [0, 112, 149]},
                         'opacity': 1,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': 0.0015,
                                           'pos_y': -0.0141,
                                           'pos_z': 0.007,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0.1},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 6,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0.0175,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}}]},
 'applied_size_factor': 1,
 'label': 'transparent_syringe1',
 'removable_states': []}

ROOT_PART = Part(
    id='root',
    root_link_id='root',
)

END_TUBE_PART = Part(
    id='end_tube',
    root_link_id='end_tube',
)

SIDE_FLANGE_PART = Part(
    id='side_flange',
    root_link_id='side_flange',
)

SIDE_FLANGE__1_PART = Part(
    id='side_flange__1',
    root_link_id='side_flange__1',
)

SLIDING_DISK_PART = Part(
    id='sliding_disk',
    root_link_id='sliding_disk',
)

SLIDING_WEB_A_PART = Part(
    id='sliding_web_a',
    root_link_id='sliding_web_a',
)

SLIDING_WEB_B_PART = Part(
    id='sliding_web_b',
    root_link_id='sliding_web_b',
)

TOP_DISK_PART = Part(
    id='top_disk',
    root_link_id='top_disk',
)

FINE_MARKS_PART = Part(
    id='fine_marks',
    root_link_id='fine_marks',
)

FINE_MARKS__1_PART = Part(
    id='fine_marks__1',
    root_link_id='fine_marks__1',
)

FINE_MARKS__2_PART = Part(
    id='fine_marks__2',
    root_link_id='fine_marks__2',
)

FINE_MARKS__3_PART = Part(
    id='fine_marks__3',
    root_link_id='fine_marks__3',
)

FINE_MARKS__4_PART = Part(
    id='fine_marks__4',
    root_link_id='fine_marks__4',
)

FINE_MARKS__5_PART = Part(
    id='fine_marks__5',
    root_link_id='fine_marks__5',
)

FINE_MARKS__6_PART = Part(
    id='fine_marks__6',
    root_link_id='fine_marks__6',
)

FINE_MARKS__7_PART = Part(
    id='fine_marks__7',
    root_link_id='fine_marks__7',
)

FINE_MARKS__8_PART = Part(
    id='fine_marks__8',
    root_link_id='fine_marks__8',
)

FINE_MARKS__9_PART = Part(
    id='fine_marks__9',
    root_link_id='fine_marks__9',
)

FINE_MARKS__10_PART = Part(
    id='fine_marks__10',
    root_link_id='fine_marks__10',
)

FINE_MARKS__11_PART = Part(
    id='fine_marks__11',
    root_link_id='fine_marks__11',
)

FINE_MARKS__12_PART = Part(
    id='fine_marks__12',
    root_link_id='fine_marks__12',
)

FINE_MARKS__13_PART = Part(
    id='fine_marks__13',
    root_link_id='fine_marks__13',
)

FINE_MARKS__14_PART = Part(
    id='fine_marks__14',
    root_link_id='fine_marks__14',
)

FINE_MARKS__15_PART = Part(
    id='fine_marks__15',
    root_link_id='fine_marks__15',
)

FINE_MARKS__16_PART = Part(
    id='fine_marks__16',
    root_link_id='fine_marks__16',
)

FINE_MARKS__17_PART = Part(
    id='fine_marks__17',
    root_link_id='fine_marks__17',
)

FINE_MARKS__18_PART = Part(
    id='fine_marks__18',
    root_link_id='fine_marks__18',
)

FINE_MARKS__19_PART = Part(
    id='fine_marks__19',
    root_link_id='fine_marks__19',
)

FINE_MARKS__20_PART = Part(
    id='fine_marks__20',
    root_link_id='fine_marks__20',
)

FINE_MARKS__21_PART = Part(
    id='fine_marks__21',
    root_link_id='fine_marks__21',
)

FINE_MARKS__22_PART = Part(
    id='fine_marks__22',
    root_link_id='fine_marks__22',
)

FINE_MARKS__23_PART = Part(
    id='fine_marks__23',
    root_link_id='fine_marks__23',
)

FINE_MARKS__24_PART = Part(
    id='fine_marks__24',
    root_link_id='fine_marks__24',
)

FINE_MARKS__25_PART = Part(
    id='fine_marks__25',
    root_link_id='fine_marks__25',
)

FINE_MARKS__26_PART = Part(
    id='fine_marks__26',
    root_link_id='fine_marks__26',
)

FINE_MARKS__27_PART = Part(
    id='fine_marks__27',
    root_link_id='fine_marks__27',
)

FINE_MARKS__28_PART = Part(
    id='fine_marks__28',
    root_link_id='fine_marks__28',
)

MAJOR_MARKS_PART = Part(
    id='major_marks',
    root_link_id='major_marks',
)

MAJOR_MARKS__1_PART = Part(
    id='major_marks__1',
    root_link_id='major_marks__1',
)

MAJOR_MARKS__2_PART = Part(
    id='major_marks__2',
    root_link_id='major_marks__2',
)

MAJOR_MARKS__3_PART = Part(
    id='major_marks__3',
    root_link_id='major_marks__3',
)

MAJOR_MARKS__4_PART = Part(
    id='major_marks__4',
    root_link_id='major_marks__4',
)

MAJOR_MARKS__5_PART = Part(
    id='major_marks__5',
    root_link_id='major_marks__5',
)

PARTS = {
    'root': ROOT_PART,
    'end_tube': END_TUBE_PART,
    'side_flange': SIDE_FLANGE_PART,
    'side_flange__1': SIDE_FLANGE__1_PART,
    'sliding_disk': SLIDING_DISK_PART,
    'sliding_web_a': SLIDING_WEB_A_PART,
    'sliding_web_b': SLIDING_WEB_B_PART,
    'top_disk': TOP_DISK_PART,
    'fine_marks': FINE_MARKS_PART,
    'fine_marks__1': FINE_MARKS__1_PART,
    'fine_marks__2': FINE_MARKS__2_PART,
    'fine_marks__3': FINE_MARKS__3_PART,
    'fine_marks__4': FINE_MARKS__4_PART,
    'fine_marks__5': FINE_MARKS__5_PART,
    'fine_marks__6': FINE_MARKS__6_PART,
    'fine_marks__7': FINE_MARKS__7_PART,
    'fine_marks__8': FINE_MARKS__8_PART,
    'fine_marks__9': FINE_MARKS__9_PART,
    'fine_marks__10': FINE_MARKS__10_PART,
    'fine_marks__11': FINE_MARKS__11_PART,
    'fine_marks__12': FINE_MARKS__12_PART,
    'fine_marks__13': FINE_MARKS__13_PART,
    'fine_marks__14': FINE_MARKS__14_PART,
    'fine_marks__15': FINE_MARKS__15_PART,
    'fine_marks__16': FINE_MARKS__16_PART,
    'fine_marks__17': FINE_MARKS__17_PART,
    'fine_marks__18': FINE_MARKS__18_PART,
    'fine_marks__19': FINE_MARKS__19_PART,
    'fine_marks__20': FINE_MARKS__20_PART,
    'fine_marks__21': FINE_MARKS__21_PART,
    'fine_marks__22': FINE_MARKS__22_PART,
    'fine_marks__23': FINE_MARKS__23_PART,
    'fine_marks__24': FINE_MARKS__24_PART,
    'fine_marks__25': FINE_MARKS__25_PART,
    'fine_marks__26': FINE_MARKS__26_PART,
    'fine_marks__27': FINE_MARKS__27_PART,
    'fine_marks__28': FINE_MARKS__28_PART,
    'major_marks': MAJOR_MARKS_PART,
    'major_marks__1': MAJOR_MARKS__1_PART,
    'major_marks__2': MAJOR_MARKS__2_PART,
    'major_marks__3': MAJOR_MARKS__3_PART,
    'major_marks__4': MAJOR_MARKS__4_PART,
    'major_marks__5': MAJOR_MARKS__5_PART,
}

ROOT_LINK = Link(
    id='root',
    source_path='/Root/Link_0_conical_hollow_164348_355748',
    shape_ids=('root',),
    reference_world=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
)

END_TUBE_LINK = Link(
    id='end_tube',
    source_path='/Root/Link_1_conical_hollow_164348_365764',
    shape_ids=('end_tube',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, -0.99999999999994, 3.464102070634827e-07, 0.0),
 (0.0, -3.464102070634827e-07, -0.99999999999994, 0.0),
 (0.0, 0.0, 0.0, 1.0)),
)

SIDE_FLANGE_LINK = Link(
    id='side_flange',
    source_path='/Root/Link_2_rounded_box_closed_164348_374759',
    shape_ids=('side_flange',),
    reference_world=((1.0, 0.0, 0.0, -0.017),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.117),
 (0.0, 0.0, 0.0, 1.0)),
)

SIDE_FLANGE__1_LINK = Link(
    id='side_flange__1',
    source_path='/Root/Link_3_rounded_box_closed_164348_486141',
    shape_ids=('side_flange__1',),
    reference_world=((1.0, 0.0, 0.0, 0.017),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.117),
 (0.0, 0.0, 0.0, 1.0)),
)

SLIDING_DISK_LINK = Link(
    id='sliding_disk',
    source_path='/Root/Link_4_conical_closed_164348_621828',
    shape_ids=('sliding_disk',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.002),
 (0.0, 0.0, 0.0, 1.0)),
)

SLIDING_WEB_A_LINK = Link(
    id='sliding_web_a',
    source_path='/Root/Link_5_cuboid_closed_164348_630027',
    shape_ids=('sliding_web_a',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.007),
 (0.0, 0.0, 0.0, 1.0)),
)

SLIDING_WEB_B_LINK = Link(
    id='sliding_web_b',
    source_path='/Root/Link_6_cuboid_closed_164348_632466',
    shape_ids=('sliding_web_b',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.007),
 (0.0, 0.0, 0.0, 1.0)),
)

TOP_DISK_LINK = Link(
    id='top_disk',
    source_path='/Root/Link_7_conical_closed_164348_634808',
    shape_ids=('top_disk',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.146),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS_LINK = Link(
    id='fine_marks',
    source_path='/Root/Link_8_cuboid_closed_164348_643122',
    shape_ids=('fine_marks',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.007),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__1_LINK = Link(
    id='fine_marks__1',
    source_path='/Root/Link_9_cuboid_closed_164348_645583',
    shape_ids=('fine_marks__1',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0105),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__2_LINK = Link(
    id='fine_marks__2',
    source_path='/Root/Link_10_cuboid_closed_164348_648088',
    shape_ids=('fine_marks__2',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.014),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__3_LINK = Link(
    id='fine_marks__3',
    source_path='/Root/Link_11_cuboid_closed_164348_650380',
    shape_ids=('fine_marks__3',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0175),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__4_LINK = Link(
    id='fine_marks__4',
    source_path='/Root/Link_12_cuboid_closed_164348_652695',
    shape_ids=('fine_marks__4',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.021),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__5_LINK = Link(
    id='fine_marks__5',
    source_path='/Root/Link_13_cuboid_closed_164348_655028',
    shape_ids=('fine_marks__5',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0245),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__6_LINK = Link(
    id='fine_marks__6',
    source_path='/Root/Link_14_cuboid_closed_164348_657351',
    shape_ids=('fine_marks__6',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.028),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__7_LINK = Link(
    id='fine_marks__7',
    source_path='/Root/Link_15_cuboid_closed_164348_659697',
    shape_ids=('fine_marks__7',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0315),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__8_LINK = Link(
    id='fine_marks__8',
    source_path='/Root/Link_16_cuboid_closed_164348_662013',
    shape_ids=('fine_marks__8',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.035),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__9_LINK = Link(
    id='fine_marks__9',
    source_path='/Root/Link_17_cuboid_closed_164348_664345',
    shape_ids=('fine_marks__9',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0385),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__10_LINK = Link(
    id='fine_marks__10',
    source_path='/Root/Link_18_cuboid_closed_164348_666646',
    shape_ids=('fine_marks__10',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.042),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__11_LINK = Link(
    id='fine_marks__11',
    source_path='/Root/Link_19_cuboid_closed_164348_668965',
    shape_ids=('fine_marks__11',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0455),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__12_LINK = Link(
    id='fine_marks__12',
    source_path='/Root/Link_20_cuboid_closed_164348_671289',
    shape_ids=('fine_marks__12',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.049),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__13_LINK = Link(
    id='fine_marks__13',
    source_path='/Root/Link_21_cuboid_closed_164348_673601',
    shape_ids=('fine_marks__13',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0525),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__14_LINK = Link(
    id='fine_marks__14',
    source_path='/Root/Link_22_cuboid_closed_164348_675896',
    shape_ids=('fine_marks__14',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.056),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__15_LINK = Link(
    id='fine_marks__15',
    source_path='/Root/Link_23_cuboid_closed_164348_678164',
    shape_ids=('fine_marks__15',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.059500000000000004),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__16_LINK = Link(
    id='fine_marks__16',
    source_path='/Root/Link_24_cuboid_closed_164348_680439',
    shape_ids=('fine_marks__16',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.063),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__17_LINK = Link(
    id='fine_marks__17',
    source_path='/Root/Link_25_cuboid_closed_164348_682817',
    shape_ids=('fine_marks__17',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0665),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__18_LINK = Link(
    id='fine_marks__18',
    source_path='/Root/Link_26_cuboid_closed_164348_685151',
    shape_ids=('fine_marks__18',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.07),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__19_LINK = Link(
    id='fine_marks__19',
    source_path='/Root/Link_27_cuboid_closed_164348_687468',
    shape_ids=('fine_marks__19',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.07350000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__20_LINK = Link(
    id='fine_marks__20',
    source_path='/Root/Link_28_cuboid_closed_164348_689798',
    shape_ids=('fine_marks__20',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.07700000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__21_LINK = Link(
    id='fine_marks__21',
    source_path='/Root/Link_29_cuboid_closed_164348_692126',
    shape_ids=('fine_marks__21',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.08050000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__22_LINK = Link(
    id='fine_marks__22',
    source_path='/Root/Link_30_cuboid_closed_164348_694419',
    shape_ids=('fine_marks__22',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.084),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__23_LINK = Link(
    id='fine_marks__23',
    source_path='/Root/Link_31_cuboid_closed_164348_696744',
    shape_ids=('fine_marks__23',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.08750000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__24_LINK = Link(
    id='fine_marks__24',
    source_path='/Root/Link_32_cuboid_closed_164348_699066',
    shape_ids=('fine_marks__24',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.09100000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__25_LINK = Link(
    id='fine_marks__25',
    source_path='/Root/Link_33_cuboid_closed_164348_701394',
    shape_ids=('fine_marks__25',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.0945),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__26_LINK = Link(
    id='fine_marks__26',
    source_path='/Root/Link_34_cuboid_closed_164348_703719',
    shape_ids=('fine_marks__26',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.098),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__27_LINK = Link(
    id='fine_marks__27',
    source_path='/Root/Link_35_cuboid_closed_164348_706037',
    shape_ids=('fine_marks__27',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.1015),
 (0.0, 0.0, 0.0, 1.0)),
)

FINE_MARKS__28_LINK = Link(
    id='fine_marks__28',
    source_path='/Root/Link_36_cuboid_closed_164348_708384',
    shape_ids=('fine_marks__28',),
    reference_world=((0.9582438755126969, -0.28595222510483603, 0.0, 0.004),
 (0.28595222510483603, 0.9582438755126969, 0.0, -0.0138),
 (0.0, 0.0, 0.9999999999999999, 0.10500000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS_LINK = Link(
    id='major_marks',
    source_path='/Root/Link_37_cuboid_closed_164348_710702',
    shape_ids=('major_marks',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.007),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS__1_LINK = Link(
    id='major_marks__1',
    source_path='/Root/Link_38_cuboid_closed_164348_713037',
    shape_ids=('major_marks__1',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.0245),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS__2_LINK = Link(
    id='major_marks__2',
    source_path='/Root/Link_39_cuboid_closed_164348_715379',
    shape_ids=('major_marks__2',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.042),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS__3_LINK = Link(
    id='major_marks__3',
    source_path='/Root/Link_40_cuboid_closed_164348_717693',
    shape_ids=('major_marks__3',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.059500000000000004),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS__4_LINK = Link(
    id='major_marks__4',
    source_path='/Root/Link_41_cuboid_closed_164348_720034',
    shape_ids=('major_marks__4',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.07700000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

MAJOR_MARKS__5_LINK = Link(
    id='major_marks__5',
    source_path='/Root/Link_42_cuboid_closed_164348_722342',
    shape_ids=('major_marks__5',),
    reference_world=((0.9950041652780259, -0.09983341664682673, 0.0, 0.0015),
 (0.09983341664682673, 0.9950041652780259, 0.0, -0.0141),
 (0.0, 0.0, 1.0, 0.09450000000000001),
 (0.0, 0.0, 0.0, 1.0)),
)

LINKS = {
    'root': ROOT_LINK,
    'end_tube': END_TUBE_LINK,
    'side_flange': SIDE_FLANGE_LINK,
    'side_flange__1': SIDE_FLANGE__1_LINK,
    'sliding_disk': SLIDING_DISK_LINK,
    'sliding_web_a': SLIDING_WEB_A_LINK,
    'sliding_web_b': SLIDING_WEB_B_LINK,
    'top_disk': TOP_DISK_LINK,
    'fine_marks': FINE_MARKS_LINK,
    'fine_marks__1': FINE_MARKS__1_LINK,
    'fine_marks__2': FINE_MARKS__2_LINK,
    'fine_marks__3': FINE_MARKS__3_LINK,
    'fine_marks__4': FINE_MARKS__4_LINK,
    'fine_marks__5': FINE_MARKS__5_LINK,
    'fine_marks__6': FINE_MARKS__6_LINK,
    'fine_marks__7': FINE_MARKS__7_LINK,
    'fine_marks__8': FINE_MARKS__8_LINK,
    'fine_marks__9': FINE_MARKS__9_LINK,
    'fine_marks__10': FINE_MARKS__10_LINK,
    'fine_marks__11': FINE_MARKS__11_LINK,
    'fine_marks__12': FINE_MARKS__12_LINK,
    'fine_marks__13': FINE_MARKS__13_LINK,
    'fine_marks__14': FINE_MARKS__14_LINK,
    'fine_marks__15': FINE_MARKS__15_LINK,
    'fine_marks__16': FINE_MARKS__16_LINK,
    'fine_marks__17': FINE_MARKS__17_LINK,
    'fine_marks__18': FINE_MARKS__18_LINK,
    'fine_marks__19': FINE_MARKS__19_LINK,
    'fine_marks__20': FINE_MARKS__20_LINK,
    'fine_marks__21': FINE_MARKS__21_LINK,
    'fine_marks__22': FINE_MARKS__22_LINK,
    'fine_marks__23': FINE_MARKS__23_LINK,
    'fine_marks__24': FINE_MARKS__24_LINK,
    'fine_marks__25': FINE_MARKS__25_LINK,
    'fine_marks__26': FINE_MARKS__26_LINK,
    'fine_marks__27': FINE_MARKS__27_LINK,
    'fine_marks__28': FINE_MARKS__28_LINK,
    'major_marks': MAJOR_MARKS_LINK,
    'major_marks__1': MAJOR_MARKS__1_LINK,
    'major_marks__2': MAJOR_MARKS__2_LINK,
    'major_marks__3': MAJOR_MARKS__3_LINK,
    'major_marks__4': MAJOR_MARKS__4_LINK,
    'major_marks__5': MAJOR_MARKS__5_LINK,
}


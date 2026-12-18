from ._runtime.types import Link, Part

OBJECT_ID = 'object_1'
SOURCE = {'id': 'object_1',
 'pose': {'pos_x': 0, 'pos_y': 0, 'pos_z': 0, 'roll': 0, 'pitch': 0, 'yaw': 0},
 'placement': 'estimated',
 'evidence': [1, 2, 3, 4],
 'notes': 'Upright placement follows views 3 and 4, with the longitudinal axis along '
          '+Z and the lower end at the observation-frame origin. Views 1 and 2 show '
          'the same geometry lying on its side. Rotation about the longitudinal axis '
          'is undetermined. Established internal attachment states are preserved.',
 'assembly': {'version': 'articulated_v1',
              'parts': [{'id': 'root',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.025,
                                        'outer_top_radius': 0.025,
                                        'inner_bottom_radius': 0.022,
                                        'inner_top_radius': 0.022,
                                        'height': 0.1,
                                        'segments': 64,
                                        'rings': 16},
                         'color': {'space': 'sRGB', 'rgb': [65, 22, 10]},
                         'opacity': 0.85,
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
                        {'id': 'base',
                         'primitive': 'conical_closed_shape',
                         'dimensions': {'outer_bottom_radius': 0.024,
                                        'outer_top_radius': 0.025,
                                        'height': 0.003,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [44, 19, 10]},
                         'opacity': 0.95,
                         'parent': 'root',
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
                        {'id': 'shoulder',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.025,
                                        'outer_top_radius': 0.018,
                                        'inner_bottom_radius': 0.022,
                                        'inner_top_radius': 0.015,
                                        'height': 0.012,
                                        'segments': 64,
                                        'rings': 16},
                         'color': {'space': 'sRGB', 'rgb': [67, 23, 10]},
                         'opacity': 0.85,
                         'parent': 'root',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.1,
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
                        {'id': 'neck',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.018,
                                        'outer_top_radius': 0.018,
                                        'inner_bottom_radius': 0.015,
                                        'inner_top_radius': 0.015,
                                        'height': 0.028,
                                        'segments': 64,
                                        'rings': 16},
                         'color': {'space': 'sRGB', 'rgb': [73, 29, 12]},
                         'opacity': 0.85,
                         'parent': 'shoulder',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.012,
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
                        {'id': 'neck_band',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.0195,
                                        'outer_top_radius': 0.0195,
                                        'inner_bottom_radius': 0.018,
                                        'inner_top_radius': 0.018,
                                        'height': 0.01,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [44, 23, 13]},
                         'opacity': 0.9,
                         'parent': 'neck',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.014,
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
                        {'id': 'cover',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.024,
                                        'outer_top_radius': 0.024,
                                        'inner_bottom_radius': 0.0205,
                                        'inner_top_radius': 0.0205,
                                        'height': 0.022,
                                        'segments': 64,
                                        'rings': 16},
                         'color': {'space': 'sRGB', 'rgb': [22, 40, 108]},
                         'opacity': 1,
                         'parent': 'neck',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.028,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0.022,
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
                        {'id': 'cover_top',
                         'primitive': 'conical_hollow_shape',
                         'dimensions': {'outer_bottom_radius': 0.024,
                                        'outer_top_radius': 0.024,
                                        'inner_bottom_radius': 0.012,
                                        'inner_top_radius': 0.012,
                                        'height': 0.01,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [25, 43, 112]},
                         'opacity': 1,
                         'parent': 'cover',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.022,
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
                        {'id': 'insert',
                         'primitive': 'conical_closed_shape',
                         'dimensions': {'outer_bottom_radius': 0.0204,
                                        'outer_top_radius': 0.0204,
                                        'height': 0.002,
                                        'segments': 64,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [225, 226, 217]},
                         'opacity': 1,
                         'parent': 'cover',
                         'parent_anchor': {'pos_x': 0,
                                           'pos_y': 0,
                                           'pos_z': 0.022,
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
                        {'id': 'ribs',
                         'primitive': 'conical_closed_shape',
                         'dimensions': {'outer_bottom_radius': 0.00055,
                                        'outer_top_radius': 0.00055,
                                        'height': 0.02,
                                        'segments': 32,
                                        'rings': 8},
                         'color': {'space': 'sRGB', 'rgb': [30, 48, 119]},
                         'opacity': 1,
                         'parent': 'cover',
                         'parent_anchor': {'pos_x': 0.024,
                                           'pos_y': 0,
                                           'pos_z': 0.001,
                                           'roll': 0,
                                           'pitch': 0,
                                           'yaw': 0},
                         'child_anchor': {'pos_x': 0,
                                          'pos_y': 0,
                                          'pos_z': 0,
                                          'roll': 0,
                                          'pitch': 0,
                                          'yaw': 0},
                         'repeat': {'count': 32,
                                    'step': {'pos_x': 0,
                                             'pos_y': 0,
                                             'pos_z': 0,
                                             'roll': 0,
                                             'pitch': 0,
                                             'yaw': 0.19634954084936207}},
                         'joint': {'type': 'fixed',
                                   'axis': [1, 0, 0],
                                   'lower': 0,
                                   'upper': 0,
                                   'reference': 0}}]},
 'applied_size_factor': 1,
 'label': 'tube1',
 'removable_states': [{'part': 'cover',
                       'fitted_image': 4,
                       'removed_image': 1,
                       'removed_pose': {'pos_x': 0,
                                        'pos_y': 0,
                                        'pos_z': 0.12,
                                        'roll': 0,
                                        'pitch': 0,
                                        'yaw': 0}}]}

ROOT_PART = Part(
    id='root',
    root_link_id='root',
)

BASE_PART = Part(
    id='base',
    root_link_id='base',
)

SHOULDER_PART = Part(
    id='shoulder',
    root_link_id='shoulder',
)

NECK_PART = Part(
    id='neck',
    root_link_id='neck',
)

NECK_BAND_PART = Part(
    id='neck_band',
    root_link_id='neck_band',
)

COVER_PART = Part(
    id='cover',
    root_link_id='cover',
)

COVER_TOP_PART = Part(
    id='cover_top',
    root_link_id='cover_top',
)

INSERT_PART = Part(
    id='insert',
    root_link_id='insert',
)

RIBS_PART = Part(
    id='ribs',
    root_link_id='ribs',
)

RIBS__1_PART = Part(
    id='ribs__1',
    root_link_id='ribs__1',
)

RIBS__2_PART = Part(
    id='ribs__2',
    root_link_id='ribs__2',
)

RIBS__3_PART = Part(
    id='ribs__3',
    root_link_id='ribs__3',
)

RIBS__4_PART = Part(
    id='ribs__4',
    root_link_id='ribs__4',
)

RIBS__5_PART = Part(
    id='ribs__5',
    root_link_id='ribs__5',
)

RIBS__6_PART = Part(
    id='ribs__6',
    root_link_id='ribs__6',
)

RIBS__7_PART = Part(
    id='ribs__7',
    root_link_id='ribs__7',
)

RIBS__8_PART = Part(
    id='ribs__8',
    root_link_id='ribs__8',
)

RIBS__9_PART = Part(
    id='ribs__9',
    root_link_id='ribs__9',
)

RIBS__10_PART = Part(
    id='ribs__10',
    root_link_id='ribs__10',
)

RIBS__11_PART = Part(
    id='ribs__11',
    root_link_id='ribs__11',
)

RIBS__12_PART = Part(
    id='ribs__12',
    root_link_id='ribs__12',
)

RIBS__13_PART = Part(
    id='ribs__13',
    root_link_id='ribs__13',
)

RIBS__14_PART = Part(
    id='ribs__14',
    root_link_id='ribs__14',
)

RIBS__15_PART = Part(
    id='ribs__15',
    root_link_id='ribs__15',
)

RIBS__16_PART = Part(
    id='ribs__16',
    root_link_id='ribs__16',
)

RIBS__17_PART = Part(
    id='ribs__17',
    root_link_id='ribs__17',
)

RIBS__18_PART = Part(
    id='ribs__18',
    root_link_id='ribs__18',
)

RIBS__19_PART = Part(
    id='ribs__19',
    root_link_id='ribs__19',
)

RIBS__20_PART = Part(
    id='ribs__20',
    root_link_id='ribs__20',
)

RIBS__21_PART = Part(
    id='ribs__21',
    root_link_id='ribs__21',
)

RIBS__22_PART = Part(
    id='ribs__22',
    root_link_id='ribs__22',
)

RIBS__23_PART = Part(
    id='ribs__23',
    root_link_id='ribs__23',
)

RIBS__24_PART = Part(
    id='ribs__24',
    root_link_id='ribs__24',
)

RIBS__25_PART = Part(
    id='ribs__25',
    root_link_id='ribs__25',
)

RIBS__26_PART = Part(
    id='ribs__26',
    root_link_id='ribs__26',
)

RIBS__27_PART = Part(
    id='ribs__27',
    root_link_id='ribs__27',
)

RIBS__28_PART = Part(
    id='ribs__28',
    root_link_id='ribs__28',
)

RIBS__29_PART = Part(
    id='ribs__29',
    root_link_id='ribs__29',
)

RIBS__30_PART = Part(
    id='ribs__30',
    root_link_id='ribs__30',
)

RIBS__31_PART = Part(
    id='ribs__31',
    root_link_id='ribs__31',
)

PARTS = {
    'root': ROOT_PART,
    'base': BASE_PART,
    'shoulder': SHOULDER_PART,
    'neck': NECK_PART,
    'neck_band': NECK_BAND_PART,
    'cover': COVER_PART,
    'cover_top': COVER_TOP_PART,
    'insert': INSERT_PART,
    'ribs': RIBS_PART,
    'ribs__1': RIBS__1_PART,
    'ribs__2': RIBS__2_PART,
    'ribs__3': RIBS__3_PART,
    'ribs__4': RIBS__4_PART,
    'ribs__5': RIBS__5_PART,
    'ribs__6': RIBS__6_PART,
    'ribs__7': RIBS__7_PART,
    'ribs__8': RIBS__8_PART,
    'ribs__9': RIBS__9_PART,
    'ribs__10': RIBS__10_PART,
    'ribs__11': RIBS__11_PART,
    'ribs__12': RIBS__12_PART,
    'ribs__13': RIBS__13_PART,
    'ribs__14': RIBS__14_PART,
    'ribs__15': RIBS__15_PART,
    'ribs__16': RIBS__16_PART,
    'ribs__17': RIBS__17_PART,
    'ribs__18': RIBS__18_PART,
    'ribs__19': RIBS__19_PART,
    'ribs__20': RIBS__20_PART,
    'ribs__21': RIBS__21_PART,
    'ribs__22': RIBS__22_PART,
    'ribs__23': RIBS__23_PART,
    'ribs__24': RIBS__24_PART,
    'ribs__25': RIBS__25_PART,
    'ribs__26': RIBS__26_PART,
    'ribs__27': RIBS__27_PART,
    'ribs__28': RIBS__28_PART,
    'ribs__29': RIBS__29_PART,
    'ribs__30': RIBS__30_PART,
    'ribs__31': RIBS__31_PART,
}

ROOT_LINK = Link(
    id='root',
    source_path='/Root/Link_0_conical_hollow_164715_474714',
    shape_ids=('root',),
    reference_world=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
)

BASE_LINK = Link(
    id='base',
    source_path='/Root/Link_1_conical_closed_164715_492061',
    shape_ids=('base',),
    reference_world=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
)

SHOULDER_LINK = Link(
    id='shoulder',
    source_path='/Root/Link_2_conical_hollow_164715_500993',
    shape_ids=('shoulder',),
    reference_world=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.1), (0.0, 0.0, 0.0, 1.0)),
)

NECK_LINK = Link(
    id='neck',
    source_path='/Root/Link_3_conical_hollow_164715_542813',
    shape_ids=('neck',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.112),
 (0.0, 0.0, 0.0, 1.0)),
)

NECK_BAND_LINK = Link(
    id='neck_band',
    source_path='/Root/Link_4_conical_hollow_164715_556827',
    shape_ids=('neck_band',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.126),
 (0.0, 0.0, 0.0, 1.0)),
)

COVER_LINK = Link(
    id='cover',
    source_path='/Root/Link_5_conical_hollow_164715_565174',
    shape_ids=('cover',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.11800000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

COVER_TOP_LINK = Link(
    id='cover_top',
    source_path='/Root/Link_6_conical_hollow_164715_578713',
    shape_ids=('cover_top',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.14),
 (0.0, 0.0, 0.0, 1.0)),
)

INSERT_LINK = Link(
    id='insert',
    source_path='/Root/Link_7_conical_closed_164715_586985',
    shape_ids=('insert',),
    reference_world=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.14),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS_LINK = Link(
    id='ribs',
    source_path='/Root/Link_8_conical_closed_164715_595523',
    shape_ids=('ribs',),
    reference_world=((1.0, 0.0, 0.0, 0.024),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__1_LINK = Link(
    id='ribs__1',
    source_path='/Root/Link_9_conical_closed_164715_600727',
    shape_ids=('ribs__1',),
    reference_world=((0.9807852804032307, -0.19509032201612742, 0.0, 0.023538846729677532),
 (0.19509032201612742, 0.9807852804032307, 0.0, 0.004682167728387079),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__2_LINK = Link(
    id='ribs__2',
    source_path='/Root/Link_10_conical_closed_164715_637955',
    shape_ids=('ribs__2',),
    reference_world=((0.9238795325112867, -0.38268343236508995, 0.0, 0.022173108780270886),
 (0.38268343236508995, 0.9238795325112867, 0.0, 0.009184402376762156),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__3_LINK = Link(
    id='ribs__3',
    source_path='/Root/Link_11_conical_closed_164715_643466',
    shape_ids=('ribs__3',),
    reference_world=((0.8314696123025453, -0.5555702330196017, 0.0, 0.019955270695261092),
 (0.5555702330196017, 0.8314696123025453, 0.0, 0.013333685592470458),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__4_LINK = Link(
    id='ribs__4',
    source_path='/Root/Link_12_conical_closed_164715_648620',
    shape_ids=('ribs__4',),
    reference_world=((0.7071067811865475, -0.7071067811865476, 0.0, 0.01697056274847715),
 (0.7071067811865476, 0.7071067811865475, 0.0, 0.016970562748477146),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__5_LINK = Link(
    id='ribs__5',
    source_path='/Root/Link_13_conical_closed_164715_653966',
    shape_ids=('ribs__5',),
    reference_world=((0.5555702330196021, -0.8314696123025451, 0.0, 0.013333685592470463),
 (0.8314696123025451, 0.5555702330196021, 0.0, 0.019955270695261096),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__6_LINK = Link(
    id='ribs__6',
    source_path='/Root/Link_14_conical_closed_164715_659200',
    shape_ids=('ribs__6',),
    reference_world=((0.38268343236508984, -0.9238795325112866, 0.0, 0.009184402376762163),
 (0.9238795325112866, 0.38268343236508984, 0.0, 0.022173108780270897),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__7_LINK = Link(
    id='ribs__7',
    source_path='/Root/Link_15_conical_closed_164715_664311',
    shape_ids=('ribs__7',),
    reference_world=((0.19509032201612775, -0.9807852804032305, 0.0, 0.004682167728387084),
 (0.9807852804032305, 0.19509032201612775, 0.0, 0.02353884672967755),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__8_LINK = Link(
    id='ribs__8',
    source_path='/Root/Link_16_conical_closed_164715_669587',
    shape_ids=('ribs__8',),
    reference_world=((-1.1102230246251565e-15, -1.0, 0.0, 4.145638415980895e-18),
 (1.0, -1.1102230246251565e-15, 0.0, 0.02400000000000002),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__9_LINK = Link(
    id='ribs__9',
    source_path='/Root/Link_17_conical_closed_164715_675371',
    shape_ids=('ribs__9',),
    reference_world=((-0.19509032201612772, -0.9807852804032305, 0.0, -0.004682167728387079),
 (0.9807852804032305, -0.19509032201612772, 0.0, 0.023538846729677553),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__10_LINK = Link(
    id='ribs__10',
    source_path='/Root/Link_18_conical_closed_164715_680601',
    shape_ids=('ribs__10',),
    reference_world=((-0.3826834323650887, -0.9238795325112871, 0.0, -0.009184402376762161),
 (0.9238795325112871, -0.3826834323650887, 0.0, 0.022173108780270907),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__11_LINK = Link(
    id='ribs__11',
    source_path='/Root/Link_19_conical_closed_164715_685893',
    shape_ids=('ribs__11',),
    reference_world=((-0.5555702330196014, -0.8314696123025455, 0.0, -0.013333685592470466),
 (0.8314696123025455, -0.5555702330196014, 0.0, 0.019955270695261113),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__12_LINK = Link(
    id='ribs__12',
    source_path='/Root/Link_20_conical_closed_164715_691044',
    shape_ids=('ribs__12',),
    reference_world=((-0.7071067811865475, -0.7071067811865481, 0.0, -0.01697056274847716),
 (0.7071067811865481, -0.7071067811865475, 0.0, 0.016970562748477167),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__13_LINK = Link(
    id='ribs__13',
    source_path='/Root/Link_21_conical_closed_164715_696227',
    shape_ids=('ribs__13',),
    reference_world=((-0.8314696123025456, -0.5555702330196026, 0.0, -0.019955270695261113),
 (0.5555702330196026, -0.8314696123025456, 0.0, 0.013333685592470477),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__14_LINK = Link(
    id='ribs__14',
    source_path='/Root/Link_22_conical_closed_164715_701404',
    shape_ids=('ribs__14',),
    reference_world=((-0.9238795325112867, -0.3826834323650903, 0.0, -0.022173108780270914),
 (0.3826834323650903, -0.9238795325112867, 0.0, 0.009184402376762173),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__15_LINK = Link(
    id='ribs__15',
    source_path='/Root/Link_23_conical_closed_164715_706553',
    shape_ids=('ribs__15',),
    reference_world=((-0.9807852804032305, -0.19509032201612814, 0.0, -0.023538846729677567),
 (0.19509032201612814, -0.9807852804032305, 0.0, 0.0046821677283870895),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__16_LINK = Link(
    id='ribs__16',
    source_path='/Root/Link_24_conical_closed_164715_711814',
    shape_ids=('ribs__16',),
    reference_world=((-1.0, -1.2246467991473532e-16, 0.0, -0.024000000000000042),
 (1.2246467991473532e-16, -1.0, 0.0, 5.329070518200756e-18),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__17_LINK = Link(
    id='ribs__17',
    source_path='/Root/Link_25_conical_closed_164715_717069',
    shape_ids=('ribs__17',),
    reference_world=((-0.980785280403231, 0.19509032201612883, 0.0, -0.023538846729677577),
 (-0.19509032201612883, -0.980785280403231, 0.0, -0.004682167728387082),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__18_LINK = Link(
    id='ribs__18',
    source_path='/Root/Link_26_conical_closed_164715_722390',
    shape_ids=('ribs__18',),
    reference_world=((-0.9238795325112867, 0.38268343236509006, 0.0, -0.02217310878027093),
 (-0.38268343236509006, -0.9238795325112867, 0.0, -0.009184402376762166),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__19_LINK = Link(
    id='ribs__19',
    source_path='/Root/Link_27_conical_closed_164715_727615',
    shape_ids=('ribs__19',),
    reference_world=((-0.8314696123025456, 0.5555702330196028, 0.0, -0.019955270695261127),
 (-0.5555702330196028, -0.8314696123025456, 0.0, -0.013333685592470477),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__20_LINK = Link(
    id='ribs__20',
    source_path='/Root/Link_28_conical_closed_164715_732754',
    shape_ids=('ribs__20',),
    reference_world=((-0.7071067811865465, 0.7071067811865487, 0.0, -0.01697056274847718),
 (-0.7071067811865487, -0.7071067811865465, 0.0, -0.016970562748477174),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__21_LINK = Link(
    id='ribs__21',
    source_path='/Root/Link_29_conical_closed_164715_777841',
    shape_ids=('ribs__21',),
    reference_world=((-0.5555702330196014, 0.8314696123025457, 0.0, -0.013333685592470492),
 (-0.8314696123025457, -0.5555702330196014, 0.0, -0.019955270695261127),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__22_LINK = Link(
    id='ribs__22',
    source_path='/Root/Link_30_conical_closed_164715_783055',
    shape_ids=('ribs__22',),
    reference_world=((-0.38268343236508867, 0.9238795325112871, 0.0, -0.009184402376762183),
 (-0.9238795325112871, -0.38268343236508867, 0.0, -0.02217310878027093),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__23_LINK = Link(
    id='ribs__23',
    source_path='/Root/Link_31_conical_closed_164715_788321',
    shape_ids=('ribs__23',),
    reference_world=((-0.19509032201612597, 0.980785280403231, 0.0, -0.004682167728387097),
 (-0.980785280403231, -0.19509032201612597, 0.0, -0.02353884672967759),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__24_LINK = Link(
    id='ribs__24',
    source_path='/Root/Link_32_conical_closed_164715_793774',
    shape_ids=('ribs__24',),
    reference_world=((2.6645352591003757e-15, 1.0, 0.0, -9.474708934181663e-18),
 (-1.0, 2.6645352591003757e-15, 0.0, -0.024000000000000063),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__25_LINK = Link(
    id='ribs__25',
    source_path='/Root/Link_33_conical_closed_164715_799058',
    shape_ids=('ribs__25',),
    reference_world=((0.1950903220161255, 0.9807852804032311, 0.0, 0.004682167728387082),
 (-0.9807852804032311, 0.1950903220161255, 0.0, -0.0235388467296776),
 (0.0, 0.0, 0.9999999999999999, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__26_LINK = Link(
    id='ribs__26',
    source_path='/Root/Link_34_conical_closed_164715_804202',
    shape_ids=('ribs__26',),
    reference_world=((0.3826834323650876, 0.9238795325112876, 0.0, 0.009184402376762171),
 (-0.9238795325112876, 0.3826834323650876, 0.0, -0.022173108780270952),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__27_LINK = Link(
    id='ribs__27',
    source_path='/Root/Link_35_conical_closed_164715_809535',
    shape_ids=('ribs__27',),
    reference_world=((0.5555702330196006, 0.8314696123025463, 0.0, 0.013333685592470484),
 (-0.8314696123025463, 0.5555702330196006, 0.0, -0.01995527069526115),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__28_LINK = Link(
    id='ribs__28',
    source_path='/Root/Link_36_conical_closed_164715_814970',
    shape_ids=('ribs__28',),
    reference_world=((0.7071067811865467, 0.7071067811865483, 0.0, 0.016970562748477188),
 (-0.7071067811865483, 0.7071067811865467, 0.0, -0.0169705627484772),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__29_LINK = Link(
    id='ribs__29',
    source_path='/Root/Link_37_conical_closed_164715_820144',
    shape_ids=('ribs__29',),
    reference_world=((0.8314696123025447, 0.5555702330196031, 0.0, 0.019955270695261144),
 (-0.5555702330196031, 0.8314696123025447, 0.0, -0.013333685592470506),
 (0.0, 0.0, 1.0000000000000002, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__30_LINK = Link(
    id='ribs__30',
    source_path='/Root/Link_38_conical_closed_164715_825644',
    shape_ids=('ribs__30',),
    reference_world=((0.9238795325112866, 0.3826834323650899, 0.0, 0.022173108780270952),
 (-0.3826834323650899, 0.9238795325112866, 0.0, -0.009184402376762196),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

RIBS__31_LINK = Link(
    id='ribs__31',
    source_path='/Root/Link_39_conical_closed_164715_830888',
    shape_ids=('ribs__31',),
    reference_world=((0.9807852804032305, 0.1950903220161274, 0.0, 0.023538846729677612),
 (-0.1950903220161274, 0.9807852804032305, 0.0, -0.0046821677283871025),
 (0.0, 0.0, 1.0, 0.11900000000000002),
 (0.0, 0.0, 0.0, 1.0)),
)

LINKS = {
    'root': ROOT_LINK,
    'base': BASE_LINK,
    'shoulder': SHOULDER_LINK,
    'neck': NECK_LINK,
    'neck_band': NECK_BAND_LINK,
    'cover': COVER_LINK,
    'cover_top': COVER_TOP_LINK,
    'insert': INSERT_LINK,
    'ribs': RIBS_LINK,
    'ribs__1': RIBS__1_LINK,
    'ribs__2': RIBS__2_LINK,
    'ribs__3': RIBS__3_LINK,
    'ribs__4': RIBS__4_LINK,
    'ribs__5': RIBS__5_LINK,
    'ribs__6': RIBS__6_LINK,
    'ribs__7': RIBS__7_LINK,
    'ribs__8': RIBS__8_LINK,
    'ribs__9': RIBS__9_LINK,
    'ribs__10': RIBS__10_LINK,
    'ribs__11': RIBS__11_LINK,
    'ribs__12': RIBS__12_LINK,
    'ribs__13': RIBS__13_LINK,
    'ribs__14': RIBS__14_LINK,
    'ribs__15': RIBS__15_LINK,
    'ribs__16': RIBS__16_LINK,
    'ribs__17': RIBS__17_LINK,
    'ribs__18': RIBS__18_LINK,
    'ribs__19': RIBS__19_LINK,
    'ribs__20': RIBS__20_LINK,
    'ribs__21': RIBS__21_LINK,
    'ribs__22': RIBS__22_LINK,
    'ribs__23': RIBS__23_LINK,
    'ribs__24': RIBS__24_LINK,
    'ribs__25': RIBS__25_LINK,
    'ribs__26': RIBS__26_LINK,
    'ribs__27': RIBS__27_LINK,
    'ribs__28': RIBS__28_LINK,
    'ribs__29': RIBS__29_LINK,
    'ribs__30': RIBS__30_LINK,
    'ribs__31': RIBS__31_LINK,
}


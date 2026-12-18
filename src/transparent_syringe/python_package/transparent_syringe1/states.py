from ._runtime.types import ObjectState

REFERENCE_OBJECTSTATE = ObjectState(
    id='reference',
    active_joint_ids=('end_tube',
 'side_flange',
 'side_flange__1',
 'sliding_disk',
 'sliding_web_a',
 'sliding_web_b',
 'top_disk',
 'fine_marks',
 'fine_marks__1',
 'fine_marks__2',
 'fine_marks__3',
 'fine_marks__4',
 'fine_marks__5',
 'fine_marks__6',
 'fine_marks__7',
 'fine_marks__8',
 'fine_marks__9',
 'fine_marks__10',
 'fine_marks__11',
 'fine_marks__12',
 'fine_marks__13',
 'fine_marks__14',
 'fine_marks__15',
 'fine_marks__16',
 'fine_marks__17',
 'fine_marks__18',
 'fine_marks__19',
 'fine_marks__20',
 'fine_marks__21',
 'fine_marks__22',
 'fine_marks__23',
 'fine_marks__24',
 'fine_marks__25',
 'fine_marks__26',
 'fine_marks__27',
 'fine_marks__28',
 'major_marks',
 'major_marks__1',
 'major_marks__2',
 'major_marks__3',
 'major_marks__4',
 'major_marks__5'),
)

STATE_DEFINITIONS = {
    'reference': REFERENCE_OBJECTSTATE,
}

STATES = tuple(STATE_DEFINITIONS)
REMOVABLE_STATES = []

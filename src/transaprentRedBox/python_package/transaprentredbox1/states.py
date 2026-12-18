from ._runtime.types import ObjectState

REFERENCE_OBJECTSTATE = ObjectState(
    id='reference',
    active_joint_ids=('base', 'rim', 'cover', 'cover_top'),
)

FITTED_OBJECTSTATE = ObjectState(
    id='fitted',
    active_joint_ids=('base', 'rim', 'cover', 'cover_top'),
)

STATE_DEFINITIONS = {
    'reference': REFERENCE_OBJECTSTATE,
    'fitted': FITTED_OBJECTSTATE,
}

STATES = tuple(STATE_DEFINITIONS)
REMOVABLE_STATES = [{'part': 'cover',
  'fitted_image': 1,
  'removed_image': 3,
  'removed_pose': {'pos_x': 0.1,
                   'pos_y': 0,
                   'pos_z': 0.014,
                   'roll': 3.141592653589793,
                   'pitch': 0,
                   'yaw': 0}}]

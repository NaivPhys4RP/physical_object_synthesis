from ._runtime.types import ObjectState

REFERENCE_OBJECTSTATE = ObjectState(
    id='reference',
    active_joint_ids=('base', 'side_arc'),
)

STATE_DEFINITIONS = {
    'reference': REFERENCE_OBJECTSTATE,
}

STATES = tuple(STATE_DEFINITIONS)
REMOVABLE_STATES = []

from ._runtime.types import ObjectState

REFERENCE_OBJECTSTATE = ObjectState(
    id='reference',
    active_joint_ids=('outlet',
 'side_tabs',
 'side_tabs__1',
 'sliding_disk',
 'long_web',
 'cross_web',
 'end_plate'),
)

STATE_DEFINITIONS = {
    'reference': REFERENCE_OBJECTSTATE,
}

STATES = tuple(STATE_DEFINITIONS)
REMOVABLE_STATES = []

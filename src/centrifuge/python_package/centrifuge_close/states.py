from ._runtime.types import ObjectState

REFERENCE_OBJECTSTATE = ObjectState(
    id='reference',
    active_joint_ids=('bottom_trim',
 'outer_wall',
 'inner_floor',
 'inner_disc',
 'radial_tubes',
 'radial_tubes__1',
 'radial_tubes__2',
 'radial_tubes__3',
 'radial_tubes__4',
 'radial_tubes__5',
 'radial_tubes__6',
 'radial_tubes__7',
 'center_cap',
 'center_pin',
 'front_slope',
 'panel',
 'display_windows',
 'display_windows__1',
 'lower_keys',
 'lower_keys__1',
 'lower_keys__2',
 'lower_keys__3',
 'red_key',
 'blue_key',
 'lid',
 'lid_rim',
 'lid_raised_wall',
 'lid_raised_top',
 'lid_front_tab',
 'hinge_tabs',
 'hinge_tabs__1'),
)

STATE_DEFINITIONS = {
    'reference': REFERENCE_OBJECTSTATE,
}

STATES = tuple(STATE_DEFINITIONS)
REMOVABLE_STATES = []

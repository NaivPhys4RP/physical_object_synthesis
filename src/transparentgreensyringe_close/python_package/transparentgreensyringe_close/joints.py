from ._runtime.types import Joint

OUTLET_JOINT = Joint(
    id='outlet',
    parent='root',
    child='outlet',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, -1.0, 1.0206823934513925e-11, 0.0),
 (0.0, -1.0206823934513925e-11, -1.0, 0.0),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

SIDE_TABS_JOINT = Joint(
    id='side_tabs',
    parent='root',
    child='side_tabs',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, -0.013000000268220901),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.12300000339746475),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.006000000052154064),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.0),
 (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

SIDE_TABS__1_JOINT = Joint(
    id='side_tabs__1',
    parent='root',
    child='side_tabs__1',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, -0.013000000268220901),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.12300000339746475),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, -0.03200000151991844),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.0),
 (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

SLIDING_DISK_JOINT = Joint(
    id='sliding_disk',
    parent='root',
    child='sliding_disk',
    type='prismatic',
    parent_anchor=((-3.422854177870249e-08, -0.0, -0.9999999999999993, 0.0),
 (0.0, 1.0, -0.0, 0.0),
 (0.9999999999999993, 0.0, -3.422854177870249e-08, 0.0010000000474974513),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((-3.422854177870249e-08, -0.0, -0.9999999999999993, 0.0),
 (0.0, 1.0, -0.0, 0.0),
 (0.9999999999999993, 0.0, -3.422854177870249e-08, 0.0),
 (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0.113,
    reference=0,
)

LONG_WEB_JOINT = Joint(
    id='long_web',
    parent='sliding_disk',
    child='long_web',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.004000000189989805),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

CROSS_WEB_JOINT = Joint(
    id='cross_web',
    parent='sliding_disk',
    child='cross_web',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.004000000189989805),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

END_PLATE_JOINT = Joint(
    id='end_plate',
    parent='sliding_disk',
    child='end_plate',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.14300000667572021),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

JOINTS = {
    'outlet': OUTLET_JOINT,
    'side_tabs': SIDE_TABS_JOINT,
    'side_tabs__1': SIDE_TABS__1_JOINT,
    'sliding_disk': SLIDING_DISK_JOINT,
    'long_web': LONG_WEB_JOINT,
    'cross_web': CROSS_WEB_JOINT,
    'end_plate': END_PLATE_JOINT,
}


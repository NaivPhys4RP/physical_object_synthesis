from ._runtime.types import Structural

ROOT_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

OUTLET_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

SIDE_TABS_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

SIDE_TABS__1_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

SLIDING_DISK_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

LONG_WEB_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

CROSS_WEB_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

END_PLATE_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

STRUCTURAL = {
    'root': ROOT_STRUCTURAL,
    'outlet': OUTLET_STRUCTURAL,
    'side_tabs': SIDE_TABS_STRUCTURAL,
    'side_tabs__1': SIDE_TABS__1_STRUCTURAL,
    'sliding_disk': SLIDING_DISK_STRUCTURAL,
    'long_web': LONG_WEB_STRUCTURAL,
    'cross_web': CROSS_WEB_STRUCTURAL,
    'end_plate': END_PLATE_STRUCTURAL,
}


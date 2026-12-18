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

BASE_STRUCTURAL = Structural(
    material='STEEL',
    density=7800,
    friction=0.5,
    restitution=0.1,
    transparency=1.0,
    fragility_rate=0,
    absolute_fragility=0,
)

SIDE_ARC_STRUCTURAL = Structural(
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
    'base': BASE_STRUCTURAL,
    'side_arc': SIDE_ARC_STRUCTURAL,
}


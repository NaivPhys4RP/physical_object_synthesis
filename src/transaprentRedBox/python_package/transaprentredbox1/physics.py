from ._runtime.types import PhysicalProperties

ROOT_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexDecomposition',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

BASE_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

RIM_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexDecomposition',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

COVER_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexDecomposition',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

COVER_TOP_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

PHYSICS = {
    'root': ROOT_PHYSICALPROPERTIES,
    'base': BASE_PHYSICALPROPERTIES,
    'rim': RIM_PHYSICALPROPERTIES,
    'cover': COVER_PHYSICALPROPERTIES,
    'cover_top': COVER_TOP_PHYSICALPROPERTIES,
}


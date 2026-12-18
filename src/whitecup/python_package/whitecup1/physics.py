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

SIDE_ARC_PHYSICALPROPERTIES = PhysicalProperties(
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
    'side_arc': SIDE_ARC_PHYSICALPROPERTIES,
}


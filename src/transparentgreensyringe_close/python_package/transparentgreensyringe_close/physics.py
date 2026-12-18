from ._runtime.types import PhysicalProperties

ROOT_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexDecomposition',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

OUTLET_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexDecomposition',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

SIDE_TABS_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

SIDE_TABS__1_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

SLIDING_DISK_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

LONG_WEB_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

CROSS_WEB_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

END_PLATE_PHYSICALPROPERTIES = PhysicalProperties(
    attributes={'physics:approximation': 'convexHull',
 'physics:collisionEnabled': True,
 'physics:density': 1.0,
 'physics:mass': 7800.0,
 'physics:restitution': 0.10000000149011612,
 'physics:staticFriction': 0.5},
)

PHYSICS = {
    'root': ROOT_PHYSICALPROPERTIES,
    'outlet': OUTLET_PHYSICALPROPERTIES,
    'side_tabs': SIDE_TABS_PHYSICALPROPERTIES,
    'side_tabs__1': SIDE_TABS__1_PHYSICALPROPERTIES,
    'sliding_disk': SLIDING_DISK_PHYSICALPROPERTIES,
    'long_web': LONG_WEB_PHYSICALPROPERTIES,
    'cross_web': CROSS_WEB_PHYSICALPROPERTIES,
    'end_plate': END_PLATE_PHYSICALPROPERTIES,
}


"""Combine the generated, named records into one inspectable object."""
from dataclasses import dataclass
from . import definition, geometry, joints, features, physics, states, aesthetics
from ._runtime.types import Link, Part, Joint, Shape, AttachmentSite, PhysicalProperties
from ._runtime.kinematics import Configuration
from ._runtime.validate import validate_model


@dataclass
class ObjectModel:
    id: str
    links: dict[str, Link]
    parts: dict[str, Part]
    shapes: dict[str, Shape]
    joints: dict[str, Joint]
    states: tuple
    removable_states: list
    features: dict[str, AttachmentSite]
    physics: dict[str, PhysicalProperties]
    assets: dict
    source: dict

    def at(self, state='reference', positions=None):
        if state not in self.states:
            raise KeyError(state)
        return Configuration(self, positions or {})


def load_model():
    model = ObjectModel(
        id=definition.OBJECT_ID,
        links=definition.LINKS,
        parts=definition.PARTS,
        shapes=geometry.SHAPES,
        joints=joints.JOINTS,
        states=states.STATES,
        removable_states=states.REMOVABLE_STATES,
        features=features.FEATURES,
        physics=physics.PHYSICS,
        assets=aesthetics.ASSETS,
        source=definition.SOURCE,
    )
    validate_model(model)
    return model

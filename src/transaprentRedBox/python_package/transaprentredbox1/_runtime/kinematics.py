"""Forward kinematics from the exported reference pose."""
from math import cos, sin


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def inverse_rigid(m):
    rotation = tuple(zip(*(row[:3] for row in m[:3])))
    return tuple(tuple(row) + (-sum(row[i]*m[i][3] for i in range(3)),)
                 for row in rotation) + ((0, 0, 0, 1),)


def motion(joint, delta):
    x, y, z = joint.axis
    angle = delta if joint.type == 'revolute' else 0
    distance = delta if joint.type == 'prismatic' else 0
    c, s = cos(angle), sin(angle)
    t = 1 - c
    return ((c+x*x*t, x*y*t-z*s, x*z*t+y*s, x*distance),
            (y*x*t+z*s, c+y*y*t, y*z*t-x*s, y*distance),
            (z*x*t-y*s, z*y*t+x*s, c+z*z*t, z*distance), (0, 0, 0, 1))


class LinkView:
    def __init__(self, config, key):
        self.config = config
        self.id = key

    @property
    def parent(self):
        joint = self.config.incoming.get(self.id)
        return self.config.link(joint.parent) if joint else None

    @property
    def children(self):
        return tuple(self.config.link(j.child) for j in self.config.model.joints.values()
                     if j.parent == self.id)

    @property
    def attachments(self):
        return tuple(j for j in self.config.model.joints.values() if self.id in (j.parent, j.child))

    @property
    def geometry(self):
        return tuple(self.config.model.shapes[k] for k in self.config.model.links[self.id].shape_ids)

    @property
    def world_pose(self):
        return self.config.world_pose(self.id)


class Configuration:
    def __init__(self, model, positions):
        self.model = model
        self.positions = dict(positions)
        self.incoming = {j.child: j for j in model.joints.values()}
        for key, value in self.positions.items():
            joint = model.joints[key]
            if joint.type == 'fixed' or not joint.lower <= value <= joint.upper:
                raise ValueError(f'Unsupported position for {key}: {value}')

    def link(self, key):
        if key not in self.model.links:
            raise KeyError(key)
        return LinkView(self, key)

    def part(self, key):
        return self.link(self.model.parts[key].root_link_id)

    def world_pose(self, key):
        ref = self.model.links[key].reference_world
        joint = self.incoming.get(key)
        if joint is None:
            return ref
        parent_ref = self.model.links[joint.parent].reference_world
        relative = multiply(inverse_rigid(parent_ref), ref)
        delta = self.positions.get(joint.id, joint.reference) - joint.reference
        anchor = joint.parent_anchor
        shift = multiply(multiply(anchor, motion(joint, delta)), inverse_rigid(anchor))
        return multiply(self.world_pose(joint.parent), multiply(shift, relative))

"""Portable records. Matrices use column vectors, distances metres, angles radians."""
from dataclasses import dataclass
from dataclasses import field


@dataclass(frozen=True)
class Part:
    id: str
    root_link_id: str


@dataclass(frozen=True)
class Link:
    id: str
    shape_ids: tuple
    source_path: str
    reference_world: tuple


@dataclass(frozen=True)
class Joint:
    id: str
    parent: str
    child: str
    type: str
    parent_anchor: tuple
    child_anchor: tuple
    axis: tuple
    lower: float
    upper: float
    reference: float


@dataclass(frozen=True)
class Aesthetics:
    colors: list
    texture: str | None = None
    opacity: float | None = None
    extra: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Structural:
    material: str | None = None
    density: float | None = None
    friction: float | None = None
    restitution: float | None = None
    transparency: float | None = None
    fragility_rate: float | None = None
    absolute_fragility: float | None = None
    extra: dict = field(default_factory=dict)


@dataclass(frozen=True)
class Mesh:
    path: str
    pose_in_link: tuple
    vertices: tuple
    face_counts: tuple
    face_indices: tuple
    normals: tuple
    normal_interpolation: str
    uv: tuple
    uv_indices: tuple
    uv_interpolation: str | None
    material_path: str | None

    def __getitem__(self, key):
        return getattr(self, key)


@dataclass(frozen=True)
class Shape:
    primitive: str
    dimensions: dict
    transform: dict
    meshes: tuple[Mesh, ...]
    aesthetics: Aesthetics
    structural: Structural


@dataclass(frozen=True)
class PhysicalProperties:
    attributes: dict

    @property
    def mass(self):
        return self.attributes.get("physics:mass")

    @property
    def diagonal_inertia(self):
        return self.attributes.get("physics:diagonalInertia")


@dataclass(frozen=True)
class AttachmentSite:
    joint_id: str
    endpoint: str


@dataclass(frozen=True)
class ObjectState:
    id: str
    active_joint_ids: tuple

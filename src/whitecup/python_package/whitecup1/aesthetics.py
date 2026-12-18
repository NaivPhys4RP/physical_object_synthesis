from ._runtime.types import Aesthetics
from ._assets import ASSETS

ROOT_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [218, 219, 214]}],
    texture='SOLID_T',
    opacity=1.0,
)

BASE_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [218, 219, 214]}],
    texture='SOLID_T',
    opacity=1.0,
)

SIDE_ARC_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [218, 219, 214]}],
    texture='SOLID_T',
    opacity=1.0,
)

AESTHETICS = {
    'root': ROOT_AESTHETICS,
    'base': BASE_AESTHETICS,
    'side_arc': SIDE_ARC_AESTHETICS,
}


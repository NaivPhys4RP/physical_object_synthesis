from ._runtime.types import Aesthetics
from ._assets import ASSETS

ROOT_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [224, 223, 213]}],
    texture='SOLID_T',
    opacity=0.22,
)

BASE_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [224, 223, 213]}],
    texture='SOLID_T',
    opacity=0.3,
)

RIM_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [229, 228, 219]}],
    texture='SOLID_T',
    opacity=0.32,
)

COVER_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [155, 8, 31]}],
    texture='SOLID_T',
    opacity=1.0,
)

COVER_TOP_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [165, 15, 37]}],
    texture='SOLID_T',
    opacity=1.0,
)

AESTHETICS = {
    'root': ROOT_AESTHETICS,
    'base': BASE_AESTHETICS,
    'rim': RIM_AESTHETICS,
    'cover': COVER_AESTHETICS,
    'cover_top': COVER_TOP_AESTHETICS,
}


from ._runtime.types import Aesthetics
from ._assets import ASSETS

ROOT_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [195, 213, 205]}],
    texture='SOLID_T',
    opacity=0.3,
)

OUTLET_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [195, 213, 205]}],
    texture='SOLID_T',
    opacity=0.4,
)

SIDE_TABS_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [185, 208, 198]}],
    texture='SOLID_T',
    opacity=0.55,
)

SIDE_TABS__1_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [185, 208, 198]}],
    texture='SOLID_T',
    opacity=0.55,
)

SLIDING_DISK_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [0, 137, 123]}],
    texture='SOLID_T',
    opacity=1.0,
)

LONG_WEB_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [0, 145, 129]}],
    texture='SOLID_T',
    opacity=1.0,
)

CROSS_WEB_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [0, 145, 129]}],
    texture='SOLID_T',
    opacity=1.0,
)

END_PLATE_AESTHETICS = Aesthetics(
    colors=[{'space': 'sRGB', 'rgb': [0, 143, 127]}],
    texture='SOLID_T',
    opacity=1.0,
)

AESTHETICS = {
    'root': ROOT_AESTHETICS,
    'outlet': OUTLET_AESTHETICS,
    'side_tabs': SIDE_TABS_AESTHETICS,
    'side_tabs__1': SIDE_TABS__1_AESTHETICS,
    'sliding_disk': SLIDING_DISK_AESTHETICS,
    'long_web': LONG_WEB_AESTHETICS,
    'cross_web': CROSS_WEB_AESTHETICS,
    'end_plate': END_PLATE_AESTHETICS,
}


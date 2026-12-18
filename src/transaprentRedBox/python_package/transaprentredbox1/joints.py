from ._runtime.types import Joint

BASE_JOINT = Joint(
    id='base',
    parent='root',
    child='base',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

RIM_JOINT = Joint(
    id='rim',
    parent='root',
    child='rim',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.06800000369548798),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

COVER_JOINT = Joint(
    id='cover',
    parent='root',
    child='cover',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.07800000160932541),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.009999999776482582),
 (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

COVER_TOP_JOINT = Joint(
    id='cover_top',
    parent='cover',
    child='cover_top',
    type='fixed',
    parent_anchor=((1.0, 0.0, 0.0, 0.0),
 (0.0, 1.0, 0.0, 0.0),
 (0.0, 0.0, 1.0, 0.012000000104308128),
 (0.0, 0.0, 0.0, 1.0)),
    child_anchor=((1.0, 0.0, 0.0, 0.0), (0.0, 1.0, 0.0, 0.0), (0.0, 0.0, 1.0, 0.0), (0.0, 0.0, 0.0, 1.0)),
    axis=(1.0, 0.0, 0.0),
    lower=0,
    upper=0,
    reference=0,
)

JOINTS = {
    'base': BASE_JOINT,
    'rim': RIM_JOINT,
    'cover': COVER_JOINT,
    'cover_top': COVER_TOP_JOINT,
}


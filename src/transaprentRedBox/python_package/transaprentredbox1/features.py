from ._runtime.types import AttachmentSite

BASE_ATTACHMENTSITE = AttachmentSite(
    joint_id='base',
    endpoint='parent_anchor',
)

RIM_ATTACHMENTSITE = AttachmentSite(
    joint_id='rim',
    endpoint='parent_anchor',
)

COVER_ATTACHMENTSITE = AttachmentSite(
    joint_id='cover',
    endpoint='parent_anchor',
)

COVER_TOP_ATTACHMENTSITE = AttachmentSite(
    joint_id='cover_top',
    endpoint='parent_anchor',
)

FEATURES = {
    'base': BASE_ATTACHMENTSITE,
    'rim': RIM_ATTACHMENTSITE,
    'cover': COVER_ATTACHMENTSITE,
    'cover_top': COVER_TOP_ATTACHMENTSITE,
}


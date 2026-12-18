from ._runtime.types import AttachmentSite

BASE_ATTACHMENTSITE = AttachmentSite(
    joint_id='base',
    endpoint='parent_anchor',
)

SIDE_ARC_ATTACHMENTSITE = AttachmentSite(
    joint_id='side_arc',
    endpoint='parent_anchor',
)

FEATURES = {
    'base': BASE_ATTACHMENTSITE,
    'side_arc': SIDE_ARC_ATTACHMENTSITE,
}


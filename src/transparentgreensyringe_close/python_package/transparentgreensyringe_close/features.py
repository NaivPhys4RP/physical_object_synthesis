from ._runtime.types import AttachmentSite

OUTLET_ATTACHMENTSITE = AttachmentSite(
    joint_id='outlet',
    endpoint='parent_anchor',
)

SIDE_TABS_ATTACHMENTSITE = AttachmentSite(
    joint_id='side_tabs',
    endpoint='parent_anchor',
)

SIDE_TABS__1_ATTACHMENTSITE = AttachmentSite(
    joint_id='side_tabs__1',
    endpoint='parent_anchor',
)

SLIDING_DISK_ATTACHMENTSITE = AttachmentSite(
    joint_id='sliding_disk',
    endpoint='parent_anchor',
)

LONG_WEB_ATTACHMENTSITE = AttachmentSite(
    joint_id='long_web',
    endpoint='parent_anchor',
)

CROSS_WEB_ATTACHMENTSITE = AttachmentSite(
    joint_id='cross_web',
    endpoint='parent_anchor',
)

END_PLATE_ATTACHMENTSITE = AttachmentSite(
    joint_id='end_plate',
    endpoint='parent_anchor',
)

FEATURES = {
    'outlet': OUTLET_ATTACHMENTSITE,
    'side_tabs': SIDE_TABS_ATTACHMENTSITE,
    'side_tabs__1': SIDE_TABS__1_ATTACHMENTSITE,
    'sliding_disk': SLIDING_DISK_ATTACHMENTSITE,
    'long_web': LONG_WEB_ATTACHMENTSITE,
    'cross_web': CROSS_WEB_ATTACHMENTSITE,
    'end_plate': END_PLATE_ATTACHMENTSITE,
}


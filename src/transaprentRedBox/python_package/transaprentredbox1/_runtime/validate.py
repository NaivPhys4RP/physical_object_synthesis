def validate_model(model):
    incoming = {}
    for joint in model.joints.values():
        if joint.child in incoming or not {joint.parent, joint.child} <= model.links.keys():
            raise ValueError(f'Invalid endpoints for {joint.id}')
        incoming[joint.child] = joint.parent
    for key, link in model.links.items():
        seen = set()
        ancestor = key
        while ancestor in incoming:
            if ancestor in seen:
                raise ValueError(f'Joint cycle at {ancestor}')
            seen.add(ancestor)
            ancestor = incoming[ancestor]
        for shape_id in link.shape_ids:
            if not model.shapes[shape_id].meshes:
                raise ValueError(f'Missing geometry for {shape_id}')

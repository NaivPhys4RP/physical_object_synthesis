def load_model():
    from .model import load_model as assemble
    return assemble()

__all__ = ['load_model', 'export_json', 'export_usd']


def export_usd(directory):
    """Materialize the separately embedded reference assembly for a USD viewer."""
    from pathlib import Path
    from zlib import decompress
    from .geometry import USD_LAYER
    from .aesthetics import ASSETS
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in ASSETS.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    path = directory / 'scene.usda'
    path.write_bytes(decompress(USD_LAYER))
    return path


def export_json(directory):
    """Restore the reconstruction and available compiler documents as JSON."""
    import json
    from pathlib import Path
    from .documents import DOCUMENTS
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    paths = {}
    for name, document in DOCUMENTS.items():
        path = directory / (name + '.json')
        path.write_text(json.dumps(document, indent=2), encoding='utf-8')
        paths[name] = path
    return paths

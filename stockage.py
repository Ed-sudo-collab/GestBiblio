import json
from pathlib import Path


def charger(fichier):
    chemin = Path(fichier)
    if not chemin.exists():
        return []
    with chemin.open() as f:
        return json.load(f)
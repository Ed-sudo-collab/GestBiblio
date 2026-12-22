import json
from pathlib import Path


def charger(fichier):
    chemin = Path(fichier)
    if not chemin.exists():
        return []
    with chemin.open(encoding="utf-8") as f:
        return json.load(f)


def sauvegarder(fichier, donnees):
    chemin = Path(fichier)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with chemin.open("w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)

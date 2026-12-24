from datetime import date, timedelta

from livres import FICHIER_LIVRES, lister_livres
from membres import FICHIER_MEMBRES, lister_membres
from stockage import charger, sauvegarder

FICHIER_EMPRUNTS = "data/emprunts.json"


def _verifier_livre_et_membre(livre_id, membre_id):
    livres = lister_livres()
    livre = next((l for l in livres if l.get("id") == livre_id), None)
    if livre is None:
        raise ValueError(f"Livre introuvable (id={livre_id}).")
    if not livre.get("disponible", True):
        raise ValueError(f"Le livre '{livre['titre']}' n'est pas disponible.")

    membres = lister_membres()
    membre = next((m for m in membres if m.get("id") == membre_id), None)
    if membre is None:
        raise ValueError(f"Membre introuvable (id={membre_id}).")
    if not membre.get("actif", True):
        raise ValueError(f"Le membre '{membre['nom']}' n'est pas actif.")

    return livres, livre, membres, membre

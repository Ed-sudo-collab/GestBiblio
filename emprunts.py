from datetime import date, timedelta

from livres import FICHIER as FICHIER_LIVRES, lister_livres
from membres import FICHIER as FICHIER_MEMBRES, lister_membres
from stockage import charger, sauvegarder

FICHIER = "data/emprunts.json"


def _verifier_livre_et_membre(livre_id, membre_id):
    livres = lister_livres()
    livre = next((l for l in livres if l.get("id") == livre_id), None)
    if livre is None or not livre.get("disponible", True):
        return None

    membres = lister_membres()
    membre = next((m for m in membres if m.get("id") == membre_id), None)
    if membre is None or not membre.get("actif", True):
        return None

    return livres, livre, membres, membre


def emprunter(livre_id, membre_id, duree_jours=14):
    if duree_jours < 1:
        return None
    resultat = _verifier_livre_et_membre(livre_id, membre_id)
    if resultat is None:
        return None

    livres, livre, _membres, _membre = resultat
    emprunts = charger(FICHIER)
    nouvel_id = max((e.get("id", 0) for e in emprunts), default=0) + 1
    date_emprunt = date.today()
    date_retour_prevue = date_emprunt + timedelta(days=duree_jours)

    emprunt = {
        "id": nouvel_id,
        "livre_id": livre_id,
        "membre_id": membre_id,
        "date_emprunt": date_emprunt.isoformat(),
        "date_retour_prevue": date_retour_prevue.isoformat(),
        "date_retour_effective": None,
    }
    emprunts.append(emprunt)
    sauvegarder(FICHIER, emprunts)

    livre["disponible"] = False
    sauvegarder(FICHIER_LIVRES, livres)

    return emprunt

def _trouver_emprunt_actif(emprunts, emprunt_id):
    emprunt = next((e for e in emprunts if e.get("id") == emprunt_id), None)
    if emprunt is None or emprunt.get("date_retour_effective") is not None:
        return None
    return emprunt

def rendre(emprunt_id):
    emprunts = charger(FICHIER)
    emprunt = _trouver_emprunt_actif(emprunts, emprunt_id)
    if emprunt is None:
        return None

    emprunt["date_retour_effective"] = date.today().isoformat()
    sauvegarder(FICHIER, emprunts)

    livres = charger(FICHIER_LIVRES)
    livre = next((l for l in livres if l.get("id") == emprunt.get("livre_id")), None)
    if livre is not None:
        livre["disponible"] = True
        sauvegarder(FICHIER_LIVRES, livres)

    return emprunt
def lister_emprunts_en_cours():
    emprunts = charger(FICHIER)
    return [e for e in emprunts if e.get("date_retour_effective") is None]

def calculer_jours_retard(emprunt, date_reference=None):
    """Nombre de jours après la date prévue (0 si pas de retard)."""
    echeance = emprunt.get("date_retour_prevue")
    if not echeance:
        return 0
    if date_reference is None:
        date_reference = date.today()
    elif isinstance(date_reference, str):
        date_reference = date.fromisoformat(date_reference)
    if isinstance(echeance, str):
        echeance = date.fromisoformat(echeance)
    return max((date_reference - echeance).days, 0)


def lister_retards(date_reference=None):
    return [
        emprunt
        for emprunt in lister_emprunts_en_cours()
        if calculer_jours_retard(emprunt, date_reference) > 0
    ]
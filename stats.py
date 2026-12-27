from livres import lister_livres
from membres import lister_membres
from emprunts import FICHIER as FICHIER_EMPRUNTS
from stockage import charger


def livres_plus_empruntes():
    """Classe les livres selon leur nombre total d'emprunts."""
    livres = lister_livres()
    emprunts = charger(FICHIER_EMPRUNTS)

    compteur = {}

    for emprunt in emprunts:
        livre_id = emprunt.get("livre_id")
        compteur[livre_id] = compteur.get(livre_id, 0) + 1

    classement = []

    for livre in livres:
        classement.append({
            "id": livre["id"],
            "titre": livre["titre"],
            "auteur": livre["auteur"],
            "nombre_emprunts": compteur.get(livre["id"], 0)
        })

    return sorted(
        classement,
        key=lambda livre: livre["nombre_emprunts"],
        reverse=True
    )



def membres_plus_actifs():
    """Classe les membres selon leur nombre total d'emprunts."""
    membres = lister_membres()
    emprunts = charger(FICHIER_EMPRUNTS)

    compteur = {}

    for emprunt in emprunts:
        membre_id = emprunt.get("membre_id")
        compteur[membre_id] = compteur.get(membre_id, 0) + 1

    classement = []

    for membre in membres:
        classement.append({
            "id": membre["id"],
            "nom": membre["nom"],
            "prenom": membre["prenom"],
            "nombre_emprunts": compteur.get(membre["id"], 0)
        })

    return sorted(
        classement,
        key=lambda membre: membre["nombre_emprunts"],
        reverse=True
    )


def calculer_taux_occupation():
    """Calcule le pourcentage de livres actuellement empruntés."""
    livres = lister_livres()
    total = len(livres)

    if total == 0:
        return 0

    empruntes = sum(1 for livre in livres if not livre["disponible"])

    return (empruntes / total) * 100


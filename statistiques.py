from livres import lister_livres
from emprunts import FICHIER as FICHIER_EMPRUNTS
from stockage import charger


def classer_livres_plus_empruntes():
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


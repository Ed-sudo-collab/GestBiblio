from stockage import charger, sauvegarder

FICHIER = "data/membres.json"


def inscrire_membre(nom, prenom, email, fichier=FICHIER):
    membres = charger(fichier)
    nouvel_id = max((membre["id"] for membre in membres), default=0) + 1
    membre = {
        "id": nouvel_id,
        "nom": nom,
        "prenom": prenom,
        "email": email,
        "actif": True,
    }
    membres.append(membre)
    sauvegarder(fichier, membres)
    return membre


def lister_membres(fichier=FICHIER):
    return charger(fichier)

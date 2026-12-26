from stockage import charger, sauvegarder

FICHIER = "data/membres.json"


def inscrire_membre(nom, prenom, email, fichier=FICHIER):
    if not email or not email.strip():
        raise ValueError("L'adresse e-mail est obligatoire.")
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


def modifier_membre(id_membre, nom=None, prenom=None, email=None, fichier=FICHIER):
    membres = charger(fichier)
    for membre in membres:
        if membre["id"] == id_membre:
            if nom is not None:
                membre["nom"] = nom
            if prenom is not None:
                membre["prenom"] = prenom
            if email is not None:
                membre["email"] = email
            sauvegarder(fichier, membres)
            return membre

    print("Membre introuvable.")
    return None

def desinscrire_membre(id_membre, fichier=FICHIER):
    membres = charger(fichier)
    for membre in membres:
        if membre["id"] == id_membre:
            if not membre.get("actif", True):
                return False
            membre["actif"] = False
            sauvegarder(fichier, membres)
            return True

    print("Membre introuvable.")
    return False
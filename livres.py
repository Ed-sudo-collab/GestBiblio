from stockage import charger, sauvegarder

FICHIER = "data/livres.json"


def ajouter_livre(titre, auteur, annee, fichier=FICHIER):
    livres = charger(fichier)
    nouvel_id = max((livre["id"] for livre in livres), default=0) + 1
    livre = {
        "id": nouvel_id,
        "titre": titre,
        "auteur": auteur,
        "annee": annee,
        "disponible": True,
    }
    livres.append(livre)
    sauvegarder(fichier, livres)
    return livre

def lister_livres(fichier=FICHIER):
    return charger(fichier)
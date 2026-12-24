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


def modifier_livre(id_livre, titre=None, auteur=None, annee=None, fichier=FICHIER):
    livres = charger(fichier)
    for livre in livres:
        if livre["id"] == id_livre:
            if titre is not None:
                livre["titre"] = titre
            if auteur is not None:
                livre["auteur"] = auteur
            if annee is not None:
                livre["annee"] = annee
            sauvegarder(fichier, livres)
            return livre
    return None


def supprimer_livre(id_livre, fichier=FICHIER):
    livres = charger(fichier)
    restants = [livre for livre in livres if livre["id"] != id_livre]
    if len(restants) == len(livres):
        return False
    sauvegarder(fichier, restants)
    return True


def rechercher_par_titre(titre, fichier=FICHIER):
    recherche = titre.strip().casefold()
    if not recherche:
        return []
    return [livre for livre in charger(fichier) if recherche in livre["titre"].casefold()]


def rechercher_par_auteur(auteur, fichier=FICHIER):
    recherche = auteur.strip().casefold()
    if not recherche:
        return []
    return [livre for livre in charger(fichier) if recherche in livre["auteur"].casefold()]
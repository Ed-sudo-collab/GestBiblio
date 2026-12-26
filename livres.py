from stockage import charger, sauvegarder

FICHIER = "data/livres.json"


def _resoudre_fichier(fichier):
    return FICHIER if fichier is None else fichier


def ajouter_livre(titre, auteur, annee, fichier=None):
    titre_nettoye = (titre or "").strip()
    if not titre_nettoye:
        raise ValueError("Le titre ne peut pas être vide.")

    chemin = _resoudre_fichier(fichier)
    livres = charger(chemin)
    nouvel_id = max((livre.get("id", 0) for livre in livres), default=0) + 1
    livre = {
        "id": nouvel_id,
        "titre": titre_nettoye,
        "auteur": auteur,
        "annee": annee,
        "disponible": True,
    }
    livres.append(livre)
    sauvegarder(chemin, livres)
    return livre


def lister_livres(fichier=None):
    return charger(_resoudre_fichier(fichier))


def modifier_livre(id_livre, titre=None, auteur=None, annee=None, fichier=None):
    chemin = _resoudre_fichier(fichier)
    livres = charger(chemin)
    for livre in livres:
        if livre.get("id") == id_livre:
            if titre is not None:
                titre_nettoye = titre.strip()
                if not titre_nettoye:
                    raise ValueError("Le titre ne peut pas être vide.")
                livre["titre"] = titre_nettoye
            if auteur is not None:
                livre["auteur"] = auteur
            if annee is not None:
                livre["annee"] = annee
            sauvegarder(chemin, livres)
            return livre
    return None


def supprimer_livre(id_livre, fichier=None):
    chemin = _resoudre_fichier(fichier)
    livres = charger(chemin)
    restants = [livre for livre in livres if livre.get("id") != id_livre]
    if len(restants) == len(livres):
        return False
    sauvegarder(chemin, restants)
    return True


def rechercher_par_titre(titre, fichier=None):
    recherche = (titre or "").strip().casefold()
    if not recherche:
        return []
    return [
        livre
        for livre in charger(_resoudre_fichier(fichier))
        if recherche in (livre.get("titre") or "").casefold()
    ]


def rechercher_par_auteur(auteur, fichier=None):
    recherche = (auteur or "").strip().casefold()
    if not recherche:
        return []
    return [
        livre
        for livre in charger(_resoudre_fichier(fichier))
        if recherche in (livre.get("auteur") or "").casefold()
    ]

def afficher_resultats_recherche(livres, message_vide="Aucun livre trouvé."):
    if not livres:
        print(message_vide)
        return []
    for livre in livres:
        print(
            f"[{livre.get('id')}] {livre.get('titre')} — "
            f"{livre.get('auteur')} ({livre.get('annee')})"
        )
    return livres

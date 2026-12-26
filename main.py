from livres import (
    ajouter_livre,
    lister_livres,
    rechercher_par_auteur,
    rechercher_par_titre,
)
from membres import (
    desinscrire_membre,
    inscrire_membre,
    lister_membres,
    modifier_membre,
)


def afficher_menu():
    print("\n---------- GESTBIBLIO ----------")
    print("1. Gestion des livres")
    print("2. Gestion des membres")
    print("3. Gestion des emprunts")
    print("4. Statistiques")
    print("0. Quitter")
    print("--------------------------------")


def _afficher_resultats(livres):
    if not livres:
        print("Aucun livre trouvé.")
        return
    for livre in livres:
        statut = "Disponible" if livre.get("disponible", True) else "Indisponible"
        print(
            f"[{livre['id']}] {livre['titre']} — {livre['auteur']} "
            f"({livre['annee']}) [{statut}]"
        )


def _afficher_membres(membres):
    if not membres:
        print("Aucun membre trouvé.")
        return
    for membre in membres:
        statut = "Actif" if membre.get("actif", True) else "Désinscrit"
        print(
            f"[{membre['id']}] {membre['prenom']} {membre['nom']} "
            f"— {membre['email']} [{statut}]"
        )


def _lire_id(message):
    valeur = input(message).strip()
    try:
        return int(valeur)
    except ValueError:
        print("Identifiant invalide.")
        return None


def executer_menu():
    while True:
        afficher_menu()
        try:
            choix = input("Votre choix : ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAu revoir.")
            break

        if choix == "0":
            print("Au revoir.")
            break
        if choix == "1":
            menu_livres()
        elif choix == "2":
            menu_membres()
        elif choix == "3":
            print("Module non encore branché.")
        elif choix == "4":
            print("\n--- Menu Statistiques ---")
            print("Module statistiques en cours d'intégration.")
        else:
            print("Choix invalide, veuillez réessayer.")


def menu_livres():
    while True:
        print("\n--- Menu Livres ---")
        print("1. Ajouter un livre")
        print("2. Afficher les livres")
        print("3. Rechercher un livre par titre")
        print("4. Rechercher un livre par auteur")
        print("0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            titre = input("Titre : ").strip()
            auteur = input("Auteur : ").strip()
            annee_str = input("Année : ").strip()
            try:
                annee = int(annee_str)
            except ValueError:
                print("Année invalide.")
                continue
            livre = ajouter_livre(titre, auteur, annee)
            print(f"Livre ajouté : [{livre['id']}] {livre['titre']}")
        elif choix == "2":
            _afficher_resultats(lister_livres())
        elif choix == "3":
            titre = input("Titre à rechercher : ").strip()
            _afficher_resultats(rechercher_par_titre(titre))
        elif choix == "4":
            auteur = input("Auteur à rechercher : ").strip()
            _afficher_resultats(rechercher_par_auteur(auteur))
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


def menu_membres():
    while True:
        print("\n--- Menu Membres ---")
        print("1. Inscrire un membre")
        print("2. Afficher les membres")
        print("3. Modifier un membre")
        print("4. Désinscrire un membre")
        print("0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            nom = input("Nom : ").strip()
            prenom = input("Prénom : ").strip()
            email = input("Email : ").strip()
            membre = inscrire_membre(nom, prenom, email)
            print(f"Membre inscrit : [{membre['id']}] {membre['prenom']} {membre['nom']}")
        elif choix == "2":
            _afficher_membres(lister_membres())
        elif choix == "3":
            id_membre = _lire_id("Identifiant du membre : ")
            if id_membre is None:
                continue
            nom = input("Nouveau nom (laisser vide pour garder) : ").strip() or None
            prenom = input("Nouveau prénom (laisser vide pour garder) : ").strip() or None
            email = input("Nouvel email (laisser vide pour garder) : ").strip() or None
            membre = modifier_membre(id_membre, nom=nom, prenom=prenom, email=email)
            if membre is None:
                print("Membre introuvable.")
            else:
                print(f"Membre modifié : [{membre['id']}] {membre['prenom']} {membre['nom']}")
        elif choix == "4":
            id_membre = _lire_id("Identifiant du membre : ")
            if id_membre is None:
                continue
            if desinscrire_membre(id_membre):
                print("Membre désinscrit.")
            else:
                print("Membre introuvable ou déjà désinscrit.")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    executer_menu()

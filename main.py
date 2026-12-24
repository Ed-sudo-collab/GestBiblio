from livres import (
    ajouter_livre,
    lister_livres,
    rechercher_par_auteur,
    rechercher_par_titre,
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
        elif choix in {"2", "3", "4"}:
            print("Module non encore branché.")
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


if __name__ == "__main__":
    executer_menu()
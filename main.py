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
        if choix == "2":
            menu_membres()
        elif choix in {"1", "3", "4"}:
            print("Module non encore branché.")
        else:
            print("Choix invalide, veuillez réessayer.")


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

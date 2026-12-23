def afficher_menu():
    print("\n---------- GESTBIBLIO ----------")
    print("1. Gestion des livres")
    print("2. Gestion des membres")
    print("3. Gestion des emprunts")
    print("4. Statistiques")
    print("0. Quitter")
    print("--------------------------------")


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
        if choix in {"1", "2", "3", "4"}:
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
            print("Inscrire un membre (à relier)")
        elif choix == "2":
            print("Afficher les membres (à relier)")
        elif choix == "3":
            print("Modifier un membre (à relier)")
        elif choix == "4":
            print("Désinscrire un membre (à relier)")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    executer_menu()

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
        choix = input("Votre choix : ").strip()
        if choix in {"1", "2", "3", "4"}:
            print("Module non encore branché.")
        else:
            print("Choix invalide, veuillez réessayer.")

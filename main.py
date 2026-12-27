from emprunts import (
    emprunter,
    lister_emprunts_en_cours,
    lister_retards,
    rendre,
)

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
from stats import (
    livres_plus_empruntes,
    membres_plus_actifs,
    taux_occupation,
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
        elif choix == "1":
            menu_livres()
        elif choix == "2":
            menu_membres()
        elif choix == "3":
            menu_emprunts()
        elif choix == "4":
            menu_statistiques()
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
            try:
                livre = ajouter_livre(titre, auteur, annee)
            except ValueError as exc:
                print(f"Erreur : {exc}")
                continue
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
            try:
                membre = inscrire_membre(nom, prenom, email)
                print(
                    f"Membre inscrit : [{membre['id']}] "
                    f"{membre['prenom']} {membre['nom']}"
                )
            except ValueError as erreur:
                print(erreur)

        elif choix == "2":
            _afficher_membres(lister_membres())

        elif choix == "3":
            id_membre = _lire_id("Identifiant du membre : ")
            if id_membre is None:
                continue

            nom = input("Nouveau nom (laisser vide pour garder) : ").strip() or None
            prenom = input("Nouveau prénom (laisser vide pour garder) : ").strip() or None
            email = input("Nouvel email (laisser vide pour garder) : ").strip() or None

            membre = modifier_membre(
                id_membre, nom=nom, prenom=prenom, email=email
            )
            if membre is not None:
                print(
                    f"Membre modifié : [{membre['id']}] "
                    f"{membre['prenom']} {membre['nom']}"
                )
            else:
                print("Membre introuvable.")
        elif choix == "4":
            id_membre = _lire_id("Identifiant du membre : ")
            if id_membre is None:
                continue

            resultat = desinscrire_membre(id_membre)

            if resultat is True:
                print("Membre désinscrit.")
            elif resultat is False:
                print("Ce membre est déjà désinscrit.")
            else:
                print("Membre introuvable.")

        elif choix == "0":
            break
        else:
            print("Choix invalide.")

def _afficher_emprunts(emprunts, message_vide="Aucun emprunt trouvé."):
    if not emprunts:
        print(message_vide)
        return
    for emprunt in emprunts:
        retour = emprunt.get("date_retour_effective") or "En cours"
        print(
            f"[{emprunt['id']}] Livre #{emprunt['livre_id']} "
            f"| Membre #{emprunt['membre_id']} "
            f"| Prévu : {emprunt.get('date_retour_prevue')} "
            f"| Retour : {retour}"
        )


def menu_emprunts():
    while True:
        print("\n--- Menu Emprunts ---")
        print("1. Emprunter un livre")
        print("2. Rendre un livre")
        print("3. Afficher les emprunts en cours")
        print("4. Afficher les emprunts en retard")
        print("0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            livre_id = _lire_id("Identifiant du livre : ")
            if livre_id is None:
                continue
            membre_id = _lire_id("Identifiant du membre : ")
            if membre_id is None:
                continue
            duree_str = input("Durée en jours (défaut 14) : ").strip()
            if duree_str:
                try:
                    duree_jours = int(duree_str)
                except ValueError:
                    print("Durée invalide.")
                    continue
                emprunt = emprunter(livre_id, membre_id, duree_jours=duree_jours)
            else:
                emprunt = emprunter(livre_id, membre_id)

            if emprunt is None:
                print("Emprunt impossible (durée invalide, livre indisponible ou membre introuvable).")
            else:
                print(
                    f"Emprunt enregistré : [{emprunt['id']}] "
                    f"retour prévu le {emprunt.get('date_retour_prevue')}."
                )
        elif choix == "2":
            emprunt_id = _lire_id("Identifiant de l'emprunt : ")
            if emprunt_id is None:
                continue
            emprunt = rendre(emprunt_id)
            if emprunt is None:
                print("Retour impossible (emprunt introuvable ou déjà rendu).")
            else:
                print(
                    f"Livre rendu : [{emprunt['id']}] "
                    f"({emprunt.get('date_retour_effective')})."
                )
        elif choix == "3":
            _afficher_emprunts(lister_emprunts_en_cours(), "Aucun emprunt en cours.")
        elif choix == "4":
            _afficher_emprunts(lister_retards(), "Aucun emprunt en retard.")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


def menu_statistiques():
    while True:
        print("\n--- Menu Statistiques ---")
        print("1. Livres les plus empruntés")
        print("2. Membres les plus actifs")
        print("3. Taux d'occupation")
        print("0. Retour")
        choix = input("Votre choix : ").strip()

        if choix == "1":
            classement = livres_plus_empruntes()
            if not classement:
                print("Aucun livre trouvé.")
            for livre in classement:
                print(
                    f"[{livre['id']}] {livre['titre']} — {livre['auteur']} "
                    f"({livre['nombre_emprunts']} emprunt(s))"
                )
        elif choix == "2":
            classement = membres_plus_actifs()
            if not classement:
                print("Aucun membre trouvé.")
            for membre in classement:
                print(
                    f"[{membre['id']}] {membre['prenom']} {membre['nom']} "
                    f"({membre['nombre_emprunts']} emprunt(s))"
                )
        elif choix == "3":
            print(f"Taux d'occupation : {taux_occupation()} %")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
        executer_menu()
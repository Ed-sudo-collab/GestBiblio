# GestBiblio

## 1. Présentation du projet

GestBiblio est un projet de gestion de bibliothèque réalisé dans le cadre d'un travail collaboratif.

Il a pour objectif de faciliter la gestion des livres, des membres, des emprunts et des retours au sein d'une bibliothèque.

## 2. Objectifs

Le projet vise notamment à :

- Gérer les informations relatives aux livres.
- Enregistrer les membres de la bibliothèque.
- Suivre les emprunts et les retours.
- Consulter les statistiques liées à l'utilisation de la bibliothèque.

## 3. Technologies utilisées

- Python
- Git et GitHub pour la gestion du code source.
- Trello pour l'organisation et le suivi des tâches.

## 4. Organisation du travail

Le travail est réalisé en équipe. Les tâches sont réparties entre les membres et suivies à l'aide de Trello.

Les contributions sont développées sur des branches Git distinctes, puis proposées à la relecture au moyen de Pull Requests.

## 5. Membres de l'équipe

- Joël : Coordinateur
- Judicaël : Intégrateur
- Edson : Responsable qualité
- Murielle OUÉDRAOGO : Documentaliste

## 6. Suivi du projet

- Dépôt GitHub : https://github.com/Ed-sudo-collab/GestBiblio
- Tableau Trello : https://trello.com/b/coeG40e7/gestbiblio-methodes-collaboratives

## 7. État d'avancement

L'application permet de gérer les livres, les membres, les emprunts et les statistiques depuis le menu principal.

## 8. Installation

Cloner le dépôt, puis se placer dans le dossier du projet :

git clone https://github.com/Ed-sudo-collab/GestBiblio.git
cd GestBiblio

Installer la dépendance de test indiquée dans requirements.txt :

pip install -r requirements.txt

pytest est la dépendance utilisée pour lancer les tests.

## 9. Lancement

Lancer l'application avec la commande :

python main.py

Le menu principal GESTBIBLIO s'affiche. Saisir le numéro correspondant :

### Gestion des livres (1)
- Ouvrir le sous-menu Livres pour :
  - ajouter un livre (titre, auteur, année) ;
  - afficher la liste des livres ;
  - rechercher un livre par titre ou par auteur ;
- Saisir 0 pour revenir au menu principal.

### Gestion des membres (2)
- Ouvrir le sous-menu Membres pour :
  - inscrire/ajouter un membre ;
  - afficher la liste des membres ;
  - modifier les informations d'un membre ou le désinscrire.
- Saisir 0 pour revenir au menu principal.

### Gestion des emprunts (3)
- Ouvrir le sous-menu Emprunts pour :
  - emprunter un livre (identifiant du livre, identifiant du membre, durée en jours, 14 par défaut) ;
  - rendre un livre à partir de l'identifiant de l'emprunt ;
  - afficher les emprunts en cours ;
  - afficher les emprunts en retard.
- Un emprunt est refusé si la durée est invalide, si le livre est indisponible ou si le membre est introuvable.
- Saisir 0 pour revenir au menu principal.

### Statistiques (4)
- Ouvrir le sous-menu Statistiques pour :
  - afficher les livres les plus empruntés ;
  - afficher les membres les plus actifs ;
  - afficher le taux d'occupation, c'est-à-dire le pourcentage de livres actuellement empruntés.
- Saisir 0 pour revenir au menu principal.

### Quitter (0)
- Saisir 0 depuis le menu principal pour fermer l'application proprement.

## 10. Tests

Lancer les tests depuis la racine du projet :

python -m pytest -q

Les tests couvrent le stockage JSON, les livres, les membres, les emprunts et les statistiques. Ils utilisent des fichiers temporaires et ne modifient pas les données de l'application.

## 11. Répartition des modules

- GOUMBRI Joël : Livres (`livres.py`)
- ZERBO Judicaël : Membres (`membres.py`)
- KABRÉ Edson : Emprunts (`emprunts.py`)
- OUÉDRAOGO Murielle : Statistiques (`stats.py`)

Les parties communes sont `stockage.py`, `main.py` et `tests/`.

## 12. Tableau Trello

Le suivi des tâches se fait sur le tableau Trello :

https://trello.com/b/coeG40e7/gestbiblio-methodes-collaboratives

## 13. Conflit du menu Statistiques

La branche feature/menu-stats de U04 — Ajouter le menu Statistiques a été créée depuis main avant la fusion de U03 — Ajouter le menu Emprunts.

Après la fusion de U03, le choix 3 du menu principal ouvrait déjà le menu Emprunts. Sur la branche de U04, le choix 3 affichait encore « Module non encore branché », et le choix 4 n'ouvrait pas encore le menu Statistiques. La fusion de main dans feature/menu-stats a donc créé un conflit dans main.py.

Résolution :
- garder menu_emprunts() pour le choix 3 ;
- brancher le choix 4 sur menu_statistiques(), relié à stats.py.

Vérification : le menu Emprunts et le menu Statistiques s'ouvrent tous les deux, 0 revient au menu principal, et pytest passe.

Pull request du conflit : https://github.com/Ed-sudo-collab/GestBiblio/pull/20


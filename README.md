# GestBiblio

## 1. Présentation du projet

GestBiblio est une application de gestion de bibliothèque développée en Python dans le cadre d'un projet collaboratif.

Elle permet de gérer les livres, les membres, les emprunts et les retours, ainsi que de consulter différentes statistiques sur l'activité de la bibliothèque.

## 2. Objectifs du projet

Le projet vise à :

- Gérer les informations relatives aux livres.
- Enregistrer et gérer les membres de la bibliothèque.
- Suivre les emprunts et les retours de livres.
- Identifier les emprunts en retard.
- Consulter les statistiques liées à l'utilisation de la bibliothèque.

## 3. Technologies utilisées

- **Python** : langage de programmation.
- **Git et GitHub** : gestion du code source et collaboration.
- **Trello** : organisation et suivi des tâches.
- **pytest** : exécution des tests automatisés.

## 4. Organisation du travail

Le projet est réalisé en équipe. Les tâches sont réparties entre les membres et suivies à l'aide de Trello.

Les contributions sont développées sur des branches Git distinctes, puis proposées à la relecture au moyen de Pull Requests avant leur intégration dans la branche principale.

## 5. Membres de l'équipe

- **Joël** : Coordinateur.
- **Judicaël** : Intégrateur.
- **Edson** : Responsable qualité.
- **Murielle OUÉDRAOGO** : Documentaliste et responsable des statistiques.

## 6. Fonctionnalités de l'application

### 6.1. Gestion des livres

Le module Livres permet de :

- Ajouter un livre en renseignant son titre, son auteur et son année.
- Afficher la liste des livres.
- Rechercher un livre par titre.
- Rechercher un livre par auteur.

### 6.2. Gestion des membres

Le module Membres permet de :

- Inscrire un nouveau membre.
- Afficher la liste des membres.
- Modifier les informations d'un membre.
- Désinscrire un membre.

### 6.3. Gestion des emprunts

Le module Emprunts permet de :

- Enregistrer un emprunt en précisant l'identifiant du livre et celui du membre.
- Définir une durée d'emprunt de 14 jours par défaut.
- Vérifier la disponibilité du livre et l'activité du membre avant l'emprunt.
- Enregistrer le retour d'un livre à partir de l'identifiant de l'emprunt.
- Afficher les emprunts en cours.
- Identifier les emprunts en retard.

Lorsqu'un livre est emprunté, il devient indisponible. Après son retour, il redevient disponible.

### 6.4. Statistiques

Le module Statistiques permet de consulter :

- Le classement des livres les plus empruntés.
- Le classement des membres les plus actifs.
- Le taux d'occupation de la bibliothèque, exprimé en pourcentage.

Le taux d'occupation correspond à la proportion de livres actuellement empruntés par rapport au nombre total de livres. Il est arrondi à deux décimales. Lorsque la bibliothèque ne contient aucun livre, le taux est égal à 0 %.

## 7. Installation et exécution

### 7.1. Prérequis

- Python installé sur la machine.
- Git pour récupérer le projet.

### 7.2. Récupération du projet

Cloner le dépôt :

`git clone https://github.com/Ed-sudo-collab/GestBiblio.git`

Accéder au dossier du projet :

`cd GestBiblio`

### 7.3. Installation des dépendances

Exécuter la commande :

`python -m pip install -r requirements.txt`

### 7.4. Lancement de l'application

Exécuter la commande :

`python main.py`

Le menu principal s'affiche avec les options suivantes :

1. Gestion des livres
2. Gestion des membres
3. Gestion des emprunts
4. Statistiques
0. Quitter

Chaque module possède un sous-menu. La saisie de 0 permet de revenir au menu précédent ou de quitter l'application depuis le menu principal.

## 8. Exécution des tests

Les tests automatisés permettent de vérifier le bon fonctionnement des différentes fonctionnalités de l'application.

Pour installer les dépendances si nécessaire :

`python -m pip install -r requirements.txt`

Pour exécuter l'ensemble des tests depuis la racine du projet :

`python -m pytest -q`

Les tests couvrent :

- Le stockage JSON.
- La gestion des livres.
- La gestion des membres.
- La gestion des emprunts.
- Les statistiques.

Ils utilisent des fichiers temporaires et ne modifient pas les données de l'application.

## 9. Dépôt et suivi du projet

- **Dépôt GitHub :** https://github.com/Ed-sudo-collab/GestBiblio
- **Tableau Trello :** https://trello.com/b/coeG40e7/gestbiblio-methodes-collaboratives

## 10. Conflit du menu Statistiques

La branche `feature/menu-stats` de U04 — Ajouter le menu Statistiques a été créée depuis `main` avant la fusion de U03 — Ajouter le menu Emprunts.

Après la fusion de U03, le choix 3 du menu principal ouvrait déjà le menu Emprunts. Sur la branche U04, le choix 3 affichait encore « Module non encore branché », et le choix 4 n'ouvrait pas encore le menu Statistiques. La fusion de `main` dans `feature/menu-stats` a donc créé un conflit dans `main.py`.

**Résolution :**

- Conserver `menu_emprunts()` pour le choix 3.
- Relier le choix 4 à `menu_statistiques()`, lui-même relié à `stats.py`.

**Vérification :** les menus Emprunts et Statistiques s'ouvrent correctement, la saisie de 0 permet de revenir au menu principal et les tests automatisés passent.

Pull Request liée : https://github.com/Ed-sudo-collab/GestBiblio/pull/20

## 11. Répartition des modules

- GOUMBRI Joël : Livres (`livres.py`)
- ZERBO Judicaël : Membres (`membres.py`)
- KABRÉ Edson : Emprunts (`emprunts.py`)
- OUÉDRAOGO Murielle : Statistiques (`stats.py`)

Les parties communes sont `stockage.py`, `main.py` et `tests/`.

---

**GestBiblio — Projet collaboratif de gestion de bibliothèque.**

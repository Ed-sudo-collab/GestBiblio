
# Charte d'équipe — Projet GestBiblio

## 1. Présentation de l'équipe

L'équipe est composée de quatre membres :

- GOUMBRI Joël : Coordinateur — Module : Livres — GitHub : goumbrijoel777-rgb
- ZERBO Judicaël : Intégrateur — Module : Membres — GitHub : Ed-sudo-collab
- KABRÉ Edson : Responsable qualité — Module : Emprunts — GitHub : supermanouaga-ai
- OUÉDRAOGO Murielle : Documentaliste du jalon 1 et responsable Statistiques — Module : Statistiques — GitHub : MimiDuboule

## 2. Organisation du travail

Les tâches sont réparties entre les membres selon leurs responsabilités et les modules qui leur sont attribués.

Chaque membre travaille sur sa propre branche Git avant de proposer ses modifications à travers une Pull Request.

## 3. Communication et suivi

Tableau Trello : https://trello.com/b/coeG40e7/gestbiblio-methodes-collaboratives

Un point d'équipe est organisé chaque jour à 23 h afin de suivre l'avancement du projet.

## 4. Relecture des contributions

Chaque contribution doit être relue par les autres membres de l'équipe.

Un délai de 24 heures est accordé pour effectuer les relectures.

## 5. Gestion du code source

Le dépôt GitHub du projet est : https://github.com/Ed-sudo-collab/GestBiblio

Les modifications sont réalisées sur des branches distinctes. Chaque tâche correspond à une branche et à une Pull Request.

Aucun membre ne doit pousser directement ses modifications sur la branche principale main.

## 6. Nos engagements

- Je tiens mes cartes Trello à jour.
- Je préviens l'équipe si je ne peux pas tenir une tâche.
- Je relis les PR des autres avec soin.
- Je ne fusionne pas de code qui casse main.

## 7. Retour d'expérience

Quelle a été notre plus grande difficulté, et comment l'avons-nous surmontée ?

La plus grande difficulté a été le conflit dans main.py entre U03 — Ajouter le menu Emprunts et U04 — Ajouter le menu Statistiques. La branche de U04 avait été créée depuis main avant la fusion de U03. Après cette fusion, le choix 3 ouvrait déjà le menu Emprunts, alors que U04 modifiait encore les choix 3 et 4.

Nous avons surmonté cette difficulté en fusionnant main dans feature/menu-stats, en gardant menu_emprunts() pour le choix 3 et en branchant le choix 4 sur menu_statistiques(). Le conflit a été expliqué dans la pull request de U04, puis vérifié avec le menu et pytest.



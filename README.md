# Entraînement au partiel 1PROG

Ce sujet est un exercice pour s'entraîner au partiel de 1PROG. Il permet de s'assurer de la bonne compréhension des concepts suivants:
- Modélisation (UML)
- Utilisation des classes
- Héritage (classe abstraite, polymorphisme)
- Exceptions

## Contexte
On souhaite développer un programme Python permettant de gérer les emprunts de documents dans une bibliothèque.
La bibliothèque contient différents types de documents (livres, DVD) et des utilisateurs pouvant les emprunter.

## Étape 1 - Modélisation

Réaliser un diagramme de classes comprenant:
- Une classe abstraite Document
  - Attributs:
    - titre : str
    - auteur : str
    - disponible : bool
  - Méthodes:
    - emprunter()
    - retourner()
    - duree_emprunt() -> int  (méthode abstraite)

- Deux classes filles Livre et DVD:
  - Attributs:
    - duree:int (pour DVD)
    - nb_pages:int (pour Livre)
  - Méthodes
    - Les deux classes filles redéfinissent la méthode duree_emprunt() (7 jours pour un DVD, 21 pour un livre).

- Une classe Utilisateur:
  - Attributs:
    - nom : str
    - emprunts : liste de documents
  - Méthodes:
    - emprunter(document)
    - retourner(document)

## Étape 2 - Traduction en Python

La seconde étape consiste à créer le code modélisé à la partie précédente dans un fichier bibliotheque.py.

## Etape 3 - Ajout d'exceptions

La troisième étape consite à ajouter des exceptions personnalisées pour gérer les cas d'erreurs.
Elles devront être levées lorsque :
- On tente d’emprunter un document déjà emprunté
- On tente de retourner un document non emprunté

## Étape 4 - Scénarion de test

La dernière étape consite à créer un scénario de test pour votre code.
Dans un fichier principal :
1. Créer :
    - 1 livre
    - 1 DVD
    - 1 utilisateur
2. Faire emprunter les deux documents.
3. Afficher pour chacun la durée d’emprunt (polymorphisme).
4. Provoquer volontairement une exception (ré-emprunt d’un document déjà pris).
5. Gérer proprement l’erreur avec un message clair.

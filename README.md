# Gestion d'une bibliothèque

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
    - date_emprunt : date | None
  - Méthodes:
    - disponible() -> bool
    - emprunter(jour:date)
    - retourner()
    - est_en_retard(jour:date) -> bool
    - duree_emprunt() -> int  (méthode abstraite)

- Deux classes filles Livre et DVD:
  - Attributs:
    - duree_minutes:int (pour DVD)
    - nb_pages:int (pour Livre)
  - Méthodes
    - Les deux classes filles redéfinissent la méthode duree_emprunt() (7 jours pour un DVD, 21 pour un livre).

- Une classe Utilisateur:
  - Attributs:
    - nom : str
    - emprunts : liste de documents
  - Méthodes:
    - emprunter(document:Document, jour:date)
    - retourner(document)
    - documents_en_retard(jour:date) -> list[Document]
  
Un utilisateur ne peut pas avoir plus de 3 emprunts simultanés.
  
- Une classe Bibliotheque:
  - Attributs:
    - documents:list[Document]
  - Méthodes:
    - ajouter_document(document)
    - documents_disponibles() -> list[Document]
    - rechercher(titre:str) -> list[Document] : la méthode cherche un titre partiel sans tenir compte de la casse.

## Étape 2 - Traduction en Python

La seconde étape consiste à créer le code modélisé à la partie précédente dans un fichier bibliotheque.py.

## Étape 3 - Ajout d'exceptions

La troisième étape consiste à ajouter des exceptions personnalisées pour gérer les cas d'erreurs.
Elles devront être levées lorsque :
- On tente d’emprunter un document déjà emprunté
- On tente de retourner un document non emprunté ou bien emprunté par quelqu'un d'autre.
- Un utilisateur emprunte un document alors qu'il en a déjà 3.

## Étape 4 - Scénario de test

La quatrième étape consiste à créer un scénario de test pour votre code.
Dans un fichier main.py :
1. Créer une bibliothèque contenant 2 livres et 2 DVD, puis deux utilisateurs.
2. Faire emprunter un livre et un DVD à une même date.
3. Afficher la durée d'emprunt de chacun (polymorphisme).
4. Afficher ses documents en retard 10 jours plus tard.
5. Rechercher un document par son titre et afficher les documents disponibles.
6. Provoquer chacune des trois erreurs de l'étape 3 et les gérer
   avec un message clair.

## Étape 5 - Pour aller plus loin

1. Ajouter un type de document `Magazine` (empruntable 5 jours).
   Quelles classes existantes avez-vous dû modifier ? Pourquoi ?
2. (Défi) La bibliothèque possède désormais plusieurs exemplaires
   d'un même document. Proposer un nouveau diagramme de classes,
   puis adapter votre code.

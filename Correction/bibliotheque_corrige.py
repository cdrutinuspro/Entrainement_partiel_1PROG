import abc

class Document(abc.ABC):
    """
    Classe abstraite représentant un document de bibliothèque.

    Cette classe sert de base aux classes Livre et DVD.

    Attributs
    ----------
    _titre : str
        Titre du document.
    _auteur : str
        Auteur ou réalisateur du document.
    _disponible : bool
        Indique si le document est disponible à l'emprunt.

    Méthodes
    --------
    emprunter() -> None
        Marque le document comme indisponible.
    retourner() -> None
        Marque le document comme disponible.
    duree_emprunt() -> int
        Méthode abstraite retournant la durée maximale d'emprunt.
    """

    def __init__(self, titre: str, auteur: str) -> None:
        """
        Initialise un document.

        Paramètres
        ----------
        titre : str
            Titre du document.
        auteur : str
            Auteur ou réalisateur du document.
        """
        self._titre = titre
        self._auteur = auteur
        self._disponible = True

    def emprunter(self) -> None:
        """Marque le document comme emprunté."""
        self._disponible = False

    def retourner(self) -> None:
        """Marque le document comme rendu."""
        self._disponible = True

    @abc.abstractmethod
    def duree_emprunt(self) -> int:
        """
        Retourne la durée maximale de l'emprunt (en jours).

        Doit être implémentée par les classes filles.
        """
        ...


class Livre(Document):
    """
    Représente un livre de bibliothèque.

    Attributs
    ----------
    _nb_pages : int
        Nombre de pages du livre.
    """

    def __init__(self, titre: str, auteur: str, nb_pages: int) -> None:
        """
        Initialise un livre.

        Paramètres
        ----------
        titre : str
            Titre du livre.
        auteur : str
            Auteur du livre.
        nb_pages : int
            Nombre de pages.
        """
        super().__init__(titre, auteur)
        self._nb_pages = nb_pages

    def duree_emprunt(self) -> int:
        """Retourne la durée d'emprunt d'un livre (21 jours)."""
        return 21


class DVD(Document):
    """
    Représente un DVD de bibliothèque.

    Attributs
    ----------
    _duree : int
        Durée du film en minutes.
    """

    def __init__(self, titre: str, auteur: str, duree: int) -> None:
        """
        Initialise un DVD.

        Paramètres
        ----------
        titre : str
            Titre du film.
        auteur : str
            Réalisateur.
        duree : int
            Durée du film en minutes.
        """
        super().__init__(titre, auteur)
        self._duree = duree

    def duree_emprunt(self) -> int:
        """Retourne la durée d'emprunt d'un DVD (7 jours)."""
        return 7


class EmpruntInvalide(Exception):
    """
    Exception levée lorsqu'un retour est effectué sur un document non emprunté.
    """

    def __init__(self, titre: str):
        self._titre = titre

    def __str__(self):
        return f"Ce document ({self._titre}) n'avait pas été emprunté."


class DocumentIndisponible(Exception):
    """
    Exception levée lorsqu'un document déjà emprunté est redemandé.
    """

    def __init__(self, doc: Document):
        self._doc = doc

    def __str__(self):
        return (f"Ce document ({self._doc._titre}) est indisponible. "
                f"Revenez dans {self._doc.duree_emprunt()} jours.")


class Utilisateur:
    """
    Représente un utilisateur de la bibliothèque.

    Attributs
    ----------
    _nom : str
        Nom de l'utilisateur.
    _emprunts : list[Document]
        Liste des documents actuellement empruntés.
    """

    def __init__(self, nom: str):
        """
        Initialise un utilisateur.

        Paramètres
        ----------
        nom : str
            Nom de l'utilisateur.
        """
        self._nom = nom
        self._emprunts = []

    def emprunter(self, doc: Document):
        """
        Emprunte un document.

        Paramètres
        ----------
        doc : Document
            Document à emprunter.

        Lève
        ----
        DocumentIndisponible
            Si le document est déjà emprunté.
        """
        if not doc._disponible:
            raise DocumentIndisponible(doc)

        doc.emprunter()
        self._emprunts.append(doc)
        print(f"Ce document sera à rendre dans {doc.duree_emprunt()} jours.")

    def retourner(self, doc: Document):
        """
        Rend un document.

        Paramètres
        ----------
        doc : Document
            Document à retourner.

        Lève
        ----
        EmpruntInvalide
            Si le document n'avait pas été emprunté.
        """
        if doc._disponible:
            raise EmpruntInvalide(doc._titre)

        doc.retourner()
        self._emprunts.remove(doc)
        print(f"Merci {self._nom} pour le retour.")


if __name__ == "__main__":
    monte_cristo = Livre("Le Comte de Monte-Cristo", "Alexandre Dumas", 1798)
    avatar = DVD("Avatar", "James Cameron", 130)
    colas = Utilisateur("Colas")

    try:
        colas.emprunter(monte_cristo)
        colas.emprunter(avatar)
        colas.retourner(monte_cristo)
        colas.retourner(avatar)
    except Exception as e:
        print(f"Erreur : {e}")

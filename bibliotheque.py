import abc

class Document(abc.ABC):
    def __init__(self, titre:str, auteur:str) -> None:
        super().__init__()
        self._titre:str = titre
        self._auteur:str = auteur
        self._disponible:bool = True

    def emprunter(self) -> None:
        self._disponible = False

    def retourner(self) -> None:
        self._disponible = True

    @abc.abstractmethod
    def duree_emprunt(self) -> int:
        ...

class Livre(Document):
    def __init__(self, titre:str, auteur:str, nb_pages:int) -> None:
        super().__init__(titre, auteur)
        self._nb_pages:int = nb_pages

    def duree_emprunt(self) -> int:
        return 21
    
class DVD(Document):
    def __init__(self, titre:str, auteur:str, duree:int) -> None:
        super().__init__(titre, auteur)
        self._duree:int = duree

    def duree_emprunt(self) -> int:
        return 7
    
class EmpruntInvalide(Exception):
    def __init__(self, titre:str):
        super().__init__()
        self._titre:str = titre

    def __str__(self):
        return f"Ce document ({self._titre}) n'avait pas été emprunté."
    
class DocumentIndisponible(Exception):
    def __init__(self, doc:Document):
        super().__init__()
        self._doc:str = doc

    def __str__(self):
        return f"Ce document ({self._doc._titre}) est indisponible. Revenez dans {self._doc.duree_emprunt()} jours."
    
class Utilisateur:
    def __init__(self, nom:str):
        self._nom:str = nom
        self._emprunts:list[Document] = []

    def emprunter(self, doc:Document):
        if (doc._disponible == False):
            raise DocumentIndisponible(doc)
        doc.emprunter()
        self._emprunts.append(doc)
        print(f"Ce document sera à rendre dans {doc.duree_emprunt()} jours.")

    def retourner(self, doc:Document):
        if (doc._disponible):
            raise EmpruntInvalide(doc._titre)
        doc.retourner()
        self._emprunts.remove(doc)
        print(f"Merci {self._nom} pour le retour.")

    
if __name__ == "__main__":
    monte_cristo:Livre = Livre("Le Comte de Monte-Cristo", "Alexandre Dumas", 1798)
    avatar:DVD = DVD("Avatar", "James Cameron", 130)
    colas:Utilisateur = Utilisateur("Colas")

    try:
        colas.emprunter(monte_cristo)
        colas.emprunter(avatar)
        colas.retourner(monte_cristo)
        colas.retourner(avatar)
    except Exception as e:
        print(f"Erreur : {e}")



    
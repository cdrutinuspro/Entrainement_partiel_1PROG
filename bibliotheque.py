import abc 


class Document(abc.ABC):
    def __init__(self, titre :str, auteur:str, disponible:bool):
        self.titre=titre 
        self.auteur=auteur 
        self.disponible= disponible 
    
    def emprunter(self):
        if self.disponible==False:
            raise DejaEmprunte(self.titre)
        else:
            self.disponible=False

    def retourner(self):
        if self.disponible==True:
            raise PasEmprunte(self.titre)
        else:
            self.disponible= True 
    
    @abc.abstractmethod
    def duree_emprunt(self)->int:
        ...

class Livre(Document):
    def __init__(self, titre:str, auteur:str, disponible:bool, nb_pages:int):
        super().__init__(titre, auteur, disponible)
        self.nb_pages=nb_pages 
    
    def duree_emprunt(self)->int:
        print("Durée d'emprunt de 21 jours")
        return(21)
    
class DVD(Document):
    def __init__(self, titre:str, auteur:str, disponible:bool, duree:int):
        super().__init__(titre, auteur, disponible)
        self.duree=duree 
    
    def duree_emprunt(self) ->int:
        print("Durée d'emprunt de 7 jours")
        return(7)

class Utilisateur():
    def __init__(self,nom:str,liste_emprunts :list[Document]):
        self.nom=nom
        self.liste_emprunts=liste_emprunts
    
    def emprunter(self,document:Document):
        Document.emprunter(document)
        self.liste_emprunts.append(document)

    def retourner(self,document:Document):
        Document.retourner(document)
        self.liste_emprunts.remove(document)

class DejaEmprunte(Exception):
    def __init__(self,titre:str):
        super().__init__()
        self.titre=titre
    
    def __str__(self) -> str:
        return(f"Le document a déjà été emprunté{self.titre}")

class PasEmprunte(Exception):
    def __init__(self,titre:str):
        super().__init__()
        self.titre=titre

    def __str__(self)-> str:
        return(f"Le document n'a pas été emprunté{self.titre}")

if __name__=="__main__":
    livre=Livre("La grenouille à grande bouche","Elodie Nouhen",True,15)
    dvd=DVD("Raiponce","Nathan Greno",True,100)
    utilisateur=Utilisateur("Mahault",[])

    utilisateur.emprunter(livre)
    utilisateur.emprunter(dvd)

    livre.duree_emprunt()
    dvd.duree_emprunt()

    utilisateur.emprunter(livre)


import abc

class Documents(abc.ABC):
    def __init__(self, title : str, author : str, available : bool) -> None :
        self.titre : str = title
        self.auteur : str = author
        self.disponible : bool = available
    
    def emprunter(self) -> None :
        if self.disponible == False:
            raise DejaEmprunte
        else : 
            self.disponible = False

    def retourner(self) -> None :
        if self.disponible == True : 
            raise NonEmprunte
        else :
            self.disponible = True
        
    
    @abc.abstractmethod
    def duree_emprunt(self) -> int :
        ...


class Livre(Documents):
    def __init__(self, title : str, author : str, available : bool, nb_de_pages : int ) -> None : 
        super().__init__(title, author, available)
        self.nb_pages : int = nb_de_pages
    
    def duree_emprunt(self) -> int :
        return 21
    
    def __repr__(self) -> str :
        return f"Titre : '{self.titre} ; Auteur : {self.auteur} ; Disponibilité : {self.disponible} ; Nombre de pages : {self.nb_pages}"


class DVD(Documents):
    def __init__(self, title : str, author : str, available : bool, duree_dvd : int ) -> None : 
        super().__init__(title, author, available)
        self.duree : int = duree_dvd

    def duree_emprunt(self) -> int :
        return 7
    
    def __repr__(self) -> str : 
        return f"Titre : '{self.titre} ; Auteur : {self.auteur} ; Disponibilité : {self.disponible} ; Duree : {self.duree}"


class DejaEmprunte(Exception):
    def __init__(self) -> None :
        super().__init__()
    
    def __str__(self) -> str :
        return f"Le document est déjà emprunté."


class NonEmprunte(Exception):
    def __init__(self) -> None :
        super().__init__()
    
    def __str__(self) -> str :
        return f"Le document n'a pas été emprunté donc ne peut pas être retourné."
    


class Utilisateur:
    def __init__(self, name : str, liste_emprunts : list[Documents]) -> None :
        self.nom : str = name
        self.emprunts : list[Documents] = liste_emprunts
    
    def emprunter(self,document : Documents) -> None :
        Documents.emprunter(document)
        self.emprunts.append(document)
        print(self.emprunts)
    
    def retourner(self,document : Documents) -> None :
        Documents.retourner(document)
        self.emprunts.remove(document)
        print(self.emprunts)


if __name__ == "__main__":
    roman1 : Livre = Livre('Orgueil et préjugés', 'Jane Austen',True, 450)
    roman2 : Livre = Livre('Harry Potter','J.K. Rowling', False, 600)
    dvd : DVD = DVD('Le Roi Lion','Disney',True, 90)
    utilisateur : Utilisateur = Utilisateur('Manon',[roman2])

    utilisateur.emprunter(roman1)
    print(f"La durée d'emprunt est de {roman1.duree_emprunt()} jours.")
    utilisateur.emprunter(dvd)
    print(f"La durée d'emprunt est de {dvd.duree_emprunt()} jours.")
    utilisateur.retourner(roman2)
    utilisateur.retourner(roman2)


import abc

class deja_emprunté(Exception):
    def __init__(self, p_titre : str):
        super().__init__()
        self.titre = p_titre
    def __str__(self):
        return f"le document {self.titre} est déja emprunté"

class deja_retourné(Exception):
    def __init__(self, p_titre : str):
        super().__init__()
        self.titre = p_titre
    def __str__(self):
        return f"le document {self.titre} est déja retourné"

class Document(abc.ABC):
    def __init__(self, p_titre:str, p_auteur:str, p_disponible:bool):
        self.titre = p_titre
        self.auteur = p_auteur
        self.disponible = p_disponible

    def emprunter ():
        if self.disponible == False:
            raise deja_emprunté(self.titre)
        else :
            self.disponible = False
        return None
    
    def retourner ():
        if self.disponible :
            raise deja_retourné
        else:
            self.disponible = True
        return None



    def duree_emprunt():
        ...


class Livre (Document):
    def __init__(self, p_pages:int, p_titre:str, p_auteur:str, p_disponible:bool):
        super().__init__(p_titre, p_auteur, p_disponible)
        self.nb_pages = p_pages

    
    def duree_emprunt():
        return 21

class DVD (Document):
    def __init__(self,p_duree:int, p_titre:str, p_auteur:str, p_disponible:bool):
        super().__init__(p_titre, p_auteur, p_disponible)
        self.duree = p_duree
    
    def duree_emprunt():
        return 7

class Utilisateur ():
    def __init__(self, p_nom : str, p_emprunts = [Document]):
        self.nom = p_nom
        emprunts = p_emprunts
    
    def emprunter(doc : Document):
        doc.emprunter()
        emprunts.append(doc)
    
    def retourner(doc : Document):
        doc.retourner()
        emprunts.remove(doc)

largent=Livre(500, "L'argent", "Zola", True)
HP=DVD(130, "harry potter", "jk rowling", True)

Noemie=Utilisateur("Noémie", [largent, HP])

from contact import Contact

class Carnet :
    _contacts = []

    def ajouter(self, contact: Contact):
        self._contacts.append(contact)
    
    def recherche(self, fragment: str):
        contacts_trouves = []
        for c in self._contacts :
            if fragment.lower() in c.nom.lower():
                contacts_trouves.append(c)
                
        return contacts_trouves
    
    def afficher_tous(self) :
        for c in self._contacts :
            print(f"Nom : {c.nom} / lephone : {c.telephone} / Email : {c.email}")
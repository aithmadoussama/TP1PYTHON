
class Article :
    
    def __init__(self,designation: str, prix_ht: float, reference: str, stock: int):
        self.designation = designation
        self.prix_ht = prix_ht 
        self.stock = stock 
        self.reference = reference 
    
    def valeur_stock(self) -> float :
        return self.prix_ht*self.stock 
    
    def __str__(self):
        return f"Réf {self.reference} — {self.designation} : {self.stock} unités à {self.prix_ht} € HT"


        

    

    
    
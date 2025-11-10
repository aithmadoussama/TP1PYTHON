import math
class Cercle :

    def __init__(self, valeur: float):
        self._rayon = None 
        self._rayon = valeur

    @property 
    def rayon(self) -> float:
        return  self._rayon 
    
    @rayon.setter
    def rayon(self, valeur: float) -> float:
        if valeur <= 0:
             raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur
    
    @property 
    def perimetre(self) -> float:
        return 2 * math.pi * self._rayon 
    
    @property 
    def surface(self) -> float:
        return self._rayon * self._rayon * math.pi 
    

    

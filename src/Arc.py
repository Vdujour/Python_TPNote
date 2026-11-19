from Sommet import Sommet

def est_sommet(obj):
    if not isinstance(obj, Sommet):
        raise TypeError("L'objet n'est pas un sommet")

def est_nombre(obj):
    if not isinstance(obj, (int, float)):
        raise TypeError("L'objet n'est pas un nombre")

class Arc:

    # CONSTRUCTEUR
    def __init__(self, origine, destination, poids):
        est_sommet(origine)
        est_sommet(destination)
        est_nombre(poids)
        
        self._origine = origine
        self._destination = destination
        self._poids = poids

    # ToString redéfinit
    def __str__(self):
        # Retourner une description lisible de l'arc
        return f"origine: {self._origine}, destination: {self._destination}, poids: {self._poids}"
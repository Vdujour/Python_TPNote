from Sommet import Sommet

from verification import verifier_type

class Arc:

    # CONSTRUCTEUR
    def __init__(self, origine, destination, poids):
        verifier_type(origine, Sommet, "origine")
        verifier_type(destination, Sommet, "destination")
        verifier_type(poids, (int, float), "poids")

        self._origine = origine
        self._destination = destination
        self._poids = poids

    # GETTERS
    def get_origine(self):
        return self._origine

    def get_destination(self):
        return self._destination

    def get_poids(self):
        return self._poids

    # ToString redéfinit
    def __str__(self):
        # Retourner une description lisible de l'arc
        return f"{self._origine} --> {self._destination} (poids: {self._poids})"

    # Egalité redéfinie
    def __eq__(self, other):
        verifier_type(other, Arc, "arc")
        return (self._origine == other._origine and
                self._destination == other._destination)
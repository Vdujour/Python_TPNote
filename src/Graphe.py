from Sommet import Sommet
from Arc import Arc

from verification import verifier_doublon, verifier_type

class Graphe:

    # CONSTRUCTEUR
    def __init__(self):
        self._sommets = []
        self._arcs = []

    # GETTERS
    def get_sommets(self):
        return self._sommets.copy()

    def get_arcs(self):
        return self._arcs.copy()

    # ToString redéfinit
    def __str__(self):
        sommets = ", ".join(str(s) for s in self._sommets)
        arcs = ", ".join(str(a) for a in self._arcs)
        return f"Sommets : [{sommets}], Arcs : [{arcs}]"

    # MÉTHODES
    def ajouter_sommet(self, sommet):
        verifier_type(sommet, Sommet, "sommet")
        verifier_doublon(sommet, self._sommets, "sommet")
        self._sommets.append(sommet)

    def ajouter_arc(self, arc):
        verifier_type(arc, Arc, "arc")
        verifier_doublon(arc, self._arcs, "arc")
        
        if arc.get_origine() not in self._sommets or arc.get_destination() not in self._sommets:
            raise ValueError("Les sommets de l'arc doivent être présents dans le graphe")

        self._arcs.append(arc)

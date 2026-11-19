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
        return self._sommets

    def get_arcs(self):
        return self._arcs

    # ToString redéfinit
    def __str__(self):
        return f"Sommets : {self._sommets}, Arcs : {self._arcs}"

    # MÉTHODES
    def ajouter_sommet(self, sommet):
        verifier_type(sommet, Sommet, "sommet")
        verifier_doublon(sommet, self._sommets, "sommet")
        self._sommets.append(sommet)

    def ajouter_arc(self, arc):
        verifier_type(arc, Arc, "arc")
        verifier_doublon(arc, self._arcs, "arc")
        self._arcs.append(arc)

from Sommet import Sommet
from Arc import Arc

from verification import verifier_doublon, verifier_fichier, verifier_type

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

    def from_file(self, chemin):
        with open(chemin, "r", encoding="utf-8") as fichier:
            lignes = fichier.readlines()

        verifier_fichier(lignes)

        liste_sommets = lignes[0].strip()[8:].split(",")

        for sommet in liste_sommets:
            self.ajouter_sommet(Sommet(sommet.strip()))

        liste_arcs = lignes[1:]

        for arc in liste_arcs:
            origine, destination, poids = arc.strip().split(";")
            self.ajouter_arc(Arc(Sommet(origine), Sommet(destination), float(poids)))


''' 
            for sommet in list_sommets:
                self.ajouter_sommet(Sommet(sommet.strip()))
        else:
            raise ValueError("Le format du fichier est incorrect. La première ligne doit commencer par la liste des sommets.")

            
            if len(ligne.strip()) == "Sommets":
                sommets = ligne[5:].strip().split(",")
                print(f"Sommets: {ligne}")

                for sommet in sommets:
                    
                    self.ajouter_sommet(Sommet(sommet))
            
            elif len(ligne.strip()) == 5:
                arcs = ligne.strip().split(",")

                for arc in arcs:    
                    origine, destination, poids = arc.split(";")
                    
                    origine = arc[1:3].strip()
                    destination = arc[3:5].strip()
                    poids = int(arc[5:7].strip())
                    print(f"Origine: {origine}, Destination: {destination}, Poids: {poids}")

                    self.ajouter_arc(Arc(self.get_sommet(origine), self.get_sommet(destination), poids))
                    '''
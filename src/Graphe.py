from Sommet import Sommet
from Arc import Arc

from verification import verifier_doublon, verifier_fichier, verifier_sommet_dans_graphe, verifier_type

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

    def degres_entrant(self, sommet):
        verifier_type(sommet,Sommet,"sommet")
        verifier_sommet_dans_graphe(self, sommet)

        degres = 0
        for arc in self._arcs:
            if arc.get_destination() == sommet:
                degres += 1
        return degres

    def degres_sortant(self, sommet):
        verifier_type(sommet,Sommet,"sommet")
        verifier_sommet_dans_graphe(self, sommet)

        degres = 0
        for arc in self._arcs:
            if arc.get_origine() == sommet:
                degres += 1
        return degres

    def degres_total(self,sommet):
        verifier_type(sommet,Sommet,"sommet")

        return self.degres_entrant(sommet) + self.degres_sortant(sommet)

    def predecesseurs(self,sommet):
        verifier_type(sommet,Sommet,"sommet")
        verifier_sommet_dans_graphe(self, sommet)

        predecesseurs = []
        for arc in self._arcs:
            if arc.get_destination() == sommet:
                predecesseurs.append(arc.get_origine())

        return predecesseurs

    def successeurs(self,sommet):
        verifier_type(sommet,Sommet,"sommet")
        verifier_sommet_dans_graphe(self, sommet)

        successeurs = []
        for arc in self._arcs:
            if arc.get_origine() == sommet:
                successeurs.append(arc.get_destination())

        return successeurs

    def shortest_path(self, depart, arrivee):
        verifier_type(depart, Sommet, "sommet")
        verifier_sommet_dans_graphe(self, depart)

        verifier_type(arrivee, Sommet, "sommet")
        verifier_sommet_dans_graphe(self, arrivee)

        if depart == arrivee:
            return [depart], 0

        distances = {sommet: float("inf") for sommet in self._sommets}
        distances[depart] = 0
        predecesseurs = {}
        non_visites = self._sommets.copy()

        while non_visites:
            sommet_actuel = min(non_visites, key=lambda sommet: distances[sommet])

            if distances[sommet_actuel] == float("inf"):
                break

            non_visites.remove(sommet_actuel)
            if sommet_actuel == arrivee:
                break

            for arc in self._arcs:
                if arc.get_origine() != sommet_actuel:
                    continue

                voisin = arc.get_destination()
                nouvelle_distance = distances[sommet_actuel] + arc.get_poids()

                if nouvelle_distance < distances[voisin]:
                    distances[voisin] = nouvelle_distance
                    predecesseurs[voisin] = sommet_actuel

        if distances[arrivee] == float("inf"):
            return None

        chemin = [arrivee]
        while chemin[-1] != depart:
            chemin.append(predecesseurs[chemin[-1]])
        chemin.reverse()

        return chemin, distances[arrivee]

    def shortest_path_avoiding(self, depart, arrivee, interdit):
        verifier_type(depart, Sommet, "sommet")
        verifier_sommet_dans_graphe(self, depart)

        verifier_type(arrivee, Sommet, "sommet")
        verifier_sommet_dans_graphe(self, arrivee)

        verifier_type(interdit, Sommet, "sommet")
        verifier_sommet_dans_graphe(self, interdit)

        if interdit == depart or interdit == arrivee:
            raise ValueError("Le sommet interdit ne peut pas être le départ ou l'arrivée")

        if depart == arrivee:
            return [depart], 0

        distances = {sommet: float("inf") for sommet in self._sommets}
        distances[depart] = 0
        predecesseurs = {}
        non_visites = [
            sommet for sommet in self._sommets
            if sommet != interdit
        ]

        while non_visites:
            sommet_actuel = min(non_visites, key=lambda sommet: distances[sommet])

            if distances[sommet_actuel] == float("inf"):
                break

            non_visites.remove(sommet_actuel)

            if sommet_actuel == arrivee:
                break

            for arc in self._arcs:
                if arc.get_origine() != sommet_actuel:
                    continue

                voisin = arc.get_destination()
                if voisin == interdit:
                    continue

                nouvelle_distance = distances[sommet_actuel] + arc.get_poids()
                if nouvelle_distance < distances[voisin]:
                    distances[voisin] = nouvelle_distance
                    predecesseurs[voisin] = sommet_actuel

        if distances[arrivee] == float("inf"):
            return None

        chemin = [arrivee]
        while chemin[-1] != depart:
            chemin.append(predecesseurs[chemin[-1]])
        chemin.reverse()

        return chemin, distances[arrivee]

    def intersection(self, autre_graph):
        verifier_type(autre_graph, Graphe, "graphe")

        nouveau_graphe = Graphe()
        autres_sommets = autre_graph.get_sommets()
        autres_arcs = autre_graph.get_arcs()

        for sommet in self._sommets:
            if sommet in autres_sommets:
                nouveau_graphe.ajouter_sommet(sommet)

        for arc in self._arcs:
            for autre_arc in autres_arcs:
                if arc == autre_arc and arc.get_poids() == autre_arc.get_poids():
                    nouveau_graphe.ajouter_arc(
                        Arc(
                            arc.get_origine(),
                            arc.get_destination(),
                            arc.get_poids(),
                        )
                    )
                    break

        return nouveau_graphe




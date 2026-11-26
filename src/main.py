from pathlib import Path

from Arc import Arc
from Graphe import Graphe
from Sommet import Sommet


class Main:
    def __init__(self, chemin_reseau=None):
        if chemin_reseau is None:
            chemin_reseau = Path(__file__).resolve().parent / "data" / "reseau.txt"
        self.chemin_reseau = Path(chemin_reseau)

    def executer(self):
        self.partie_a()
        graphe = self.partie_b()
        self.partie_c(graphe)
        self.partie_d(graphe)
        self.partie_e(graphe)
        self.partie_f()

    def partie_a(self):
        print("\n=== Partie A - Modélisation orientée objet ===")
        graphe = Graphe()
        sommet_a = Sommet("A")
        sommet_b = Sommet("B")
        sommet_c = Sommet("C")

        for sommet in (sommet_a, sommet_b, sommet_c):
            graphe.ajouter_sommet(sommet)

        graphe.ajouter_arc(Arc(sommet_a, sommet_b, 4))
        graphe.ajouter_arc(Arc(sommet_a, sommet_c, 2))
        print(graphe)

        try:
            graphe.ajouter_sommet(Sommet("A"))
        except ValueError as erreur:
            print(f"Doublon refusé comme attendu : {erreur}")

    def partie_b(self):
        print("\n=== Partie B - Chargement du fichier ===")
        graphe = Graphe()
        graphe.from_file(self.chemin_reseau)
        print(f"Fichier chargé : {self.chemin_reseau.name}")
        print(f"{len(graphe.get_sommets())} sommets et {len(graphe.get_arcs())} arcs")
        print(graphe)
        return graphe

    def partie_c(self, graphe):
        print("\n=== Partie C - Analyse du réseau ===")
        for identifiant in ("H", "A", "B"):
            sommet = self._trouver_sommet(graphe, identifiant)
            predecesseurs = ", ".join(
                str(voisin) for voisin in graphe.predecesseurs(sommet)
            ) or "aucun"
            successeurs = ", ".join(
                str(voisin) for voisin in graphe.successeurs(sommet)
            ) or "aucun"

            print(
                f"{sommet} : degrés entrant={graphe.degres_entrant(sommet)}, "
                f"sortant={graphe.degres_sortant(sommet)}, "
                f"total={graphe.degres_total(sommet)}"
            )
            print(f"  Prédécesseurs : {predecesseurs}")
            print(f"  Successeurs : {successeurs}")

    def partie_d(self, graphe):
        print("\n=== Partie D - Plus court chemin ===")
        depart = self._trouver_sommet(graphe, "A")
        arrivee = self._trouver_sommet(graphe, "G")
        resultat = graphe.shortest_path(depart, arrivee)
        self._afficher_chemin(depart, arrivee, resultat)

        sommet_isole = self._trouver_sommet(graphe, "H")
        resultat_sans_chemin = graphe.shortest_path(sommet_isole, depart)
        self._afficher_chemin(sommet_isole, depart, resultat_sans_chemin)

    def partie_e(self, graphe):
        print("\n=== Partie E - Contrainte et comparaison ===")
        depart = self._trouver_sommet(graphe, "A")
        arrivee = self._trouver_sommet(graphe, "G")
        interdit = self._trouver_sommet(graphe, "C")
        resultat = graphe.shortest_path_avoiding(depart, arrivee, interdit)
        print(f"Itinéraire de {depart} à {arrivee} en évitant {interdit} :")
        self._afficher_chemin(depart, arrivee, resultat)

        autre_graphe = self._creer_graphe_comparaison()
        intersection = graphe.intersection(autre_graphe)
        print("Intersection avec le second graphe :")
        print(intersection)

    def partie_f(self):
        print("\n=== Partie F - Bonus ===")
        print("Aucune fonctionnalité bonus (détection de cycle ou tri topologique) "
              "n'est implémentée.")

    @staticmethod
    def _trouver_sommet(graphe, identifiant):
        for sommet in graphe.get_sommets():
            if sommet.get_identifiant() == identifiant:
                return sommet
        raise ValueError(f"Le sommet {identifiant} n'est pas présent dans le graphe")

    @staticmethod
    def _afficher_chemin(depart, arrivee, resultat):
        if resultat is None:
            print(f"Aucun chemin de {depart} à {arrivee}.")
            return

        chemin, cout = resultat
        print(" -> ".join(str(sommet) for sommet in chemin))
        print(f"Coût : {cout}")

    @staticmethod
    def _creer_graphe_comparaison():
        graphe = Graphe()
        sommets = {
            identifiant: Sommet(identifiant)
            for identifiant in ("A", "B", "C", "X")
        }
        for sommet in sommets.values():
            graphe.ajouter_sommet(sommet)

        graphe.ajouter_arc(Arc(sommets["A"], sommets["B"], 4))
        graphe.ajouter_arc(Arc(sommets["A"], sommets["C"], 99))
        graphe.ajouter_arc(Arc(sommets["C"], sommets["X"], 3))
        return graphe


if __name__ == "__main__":
    Main().executer()

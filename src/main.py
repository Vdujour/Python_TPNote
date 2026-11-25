from Sommet import Sommet
from Arc import Arc
from Graphe import Graphe

a = Sommet("A")
b = Sommet("B")
c = Sommet("C")
g = Sommet("G")
h = Sommet("H")

test= "aaa"

arc1 = Arc(a, b, 5)
arc2 = Arc(a, c, 4)

graph1 = Graphe()

graph1.ajouter_sommet(a)
graph1.ajouter_sommet(b)
graph1.ajouter_sommet(c)

graph1.ajouter_arc(arc1)
graph1.ajouter_arc(arc2)

for sommet in graph1.get_sommets():
    print(sommet)

for arc in graph1.get_arcs():
    print(arc)

print(graph1)

from pathlib import Path

chemin = Path(__file__).resolve().parent / "data" / "reseau.txt"
graphe_from_file = Graphe()
graphe_from_file.from_file(chemin)

for arc in graphe_from_file.get_arcs():
    print(arc)

print(graphe_from_file.degres_entrant(a))
print(graphe_from_file.degres_sortant(a))

print(graphe_from_file.degres_total(a))

print(graphe_from_file.predecesseurs(a))

chemin, cout = graphe_from_file.shortest_path(a, g)

print(" -> ".join(str(sommet) for sommet in chemin))
print(cout)


from Sommet import Sommet
from Arc import Arc
from Graphe import Graphe

a = Sommet("A")
b = Sommet("B")
c = Sommet("C")
f = Sommet("F")

test= "aaa"

arc1 = Arc(a, b, 5)
arc2 = Arc(a, b, 4)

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

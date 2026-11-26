import re

def verifier_type(obj, type_attendu, nom):
    if not isinstance(obj, type_attendu):
        raise TypeError(f"{nom} doit être de type {type_attendu.__name__}")
    if obj is None:
        raise ValueError(f"{nom} ne peut pas être None")

def verifier_poids(poids):
    if isinstance(poids, bool) or not isinstance(poids, (int, float)):
        raise TypeError("poids doit être de type int ou float")
    if poids is None:
        raise ValueError("poids ne peut pas être None")

    if poids < 0:
        raise ValueError("Le poids ne peut pas être négatif")

def verifier_doublon(obj, liste, nom):
    for element in liste:
        if obj == element:
            raise ValueError(f"{nom} {obj} est en doublon de {element}")

def verifier_fichier(lignes):
    if not lignes:
        raise ValueError("Le fichier est vide")

    # Vérifier que la première ligne commence par "Sommets:"
    if not lignes[0].strip().startswith("Sommets:"):
        raise ValueError("La première ligne doit être une liste de sommets (Sommets: A, B, C)")

    liste_sommets = [
        sommet.strip()
        for sommet in lignes[0].strip()[8:].split(",")
    ]

    # Regex pour vérifier le format des arcs : origine;destination;poids
    pattern = r"^[A-Za-z]+;[A-Za-z]+;\d+(?:\.\d+)?$"

    # Vérifier que les lignes suivantes contiennent des arcs valides
    for ligne in lignes[1:]:
        if not re.fullmatch(pattern, ligne.strip()):
            raise ValueError("Format attendu : origine;destination;poids")

        origine, destination, poids = ligne.strip().split(";")
        
        if origine not in liste_sommets or destination not in liste_sommets:
            raise ValueError(f"Les sommets de l'arc ({origine}, {destination}) doivent être présents dans la liste des sommets")

def verifier_sommet_dans_graphe(graph, sommet):
    if sommet not in graph.get_sommets():
        raise ValueError(f"Le sommet {sommet} n'est pas présent dans le graphe")

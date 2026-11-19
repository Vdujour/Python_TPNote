def verifier_type(obj, type_attendu, nom):
    if not isinstance(obj, type_attendu):
        raise TypeError(
            f"{nom} doit être de type {type_attendu.__name__}"
        )

def verifier_poids(poids):
    if isinstance(poids, bool) or not isinstance(poids, (int, float)):
        raise TypeError("poids doit être de type int ou float")

    if poids < 0:
        raise ValueError("Le poids ne peut pas être négatif")

def verifier_doublon(obj, liste, nom):
    for element in liste:
        if obj == element:
            raise ValueError(
                f"{nom} {obj} est en doublon de {element}"
            )
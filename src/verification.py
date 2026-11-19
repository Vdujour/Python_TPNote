def verifier_type(obj, type_attendu, nom):
    if nom != "poids":
        if not isinstance(obj, type_attendu):
            raise TypeError(f"{nom} doit être de type {type_attendu.__name__}")
    else:
        if isinstance(obj, bool) or not isinstance(obj, type_attendu):
            raise TypeError(f"{nom} doit être de type {type_attendu[0].__name__} ou {type_attendu[1].__name__}")
        if obj < 0:
            raise ValueError("Le poids ne peut pas être négatif")

def verifier_doublon(obj, liste, nom):
    for element in liste:
        if obj == element:
            raise ValueError(
                f"{nom} {obj} est en doublon de {element}"
            )

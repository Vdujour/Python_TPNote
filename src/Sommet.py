from verif_type import verifier_type

class Sommet:

    # CONSTRUCTEUR
    def __init__(self, identifiant):
        verifier_type(identifiant, str, "identifiant")
        
        self._identifiant = identifiant


    # GETTERS
    def get_identifiant(self):
        return self._identifiant

    # ToString redéfinit
    def __str__(self):
        return str(self._identifiant)

    # Egalité redéfinit
    def __eq__(self, other):
        return self._identifiant == other._identifiant

    # Hash redéfinit
    def __hash__(self):
        return hash(self._identifiant)
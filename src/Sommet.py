class Sommet :

    # CONSTRUCTEUR
    def __init__(self, identifiant):
        self._identifiant = identifiant


    # ToString redéfinit
    def __str__(self):
        return str(self._identifiant)

    # Egalité redéfinit
    def __eq__(self, other):
        return self._identifiant == other._identifiant

    # Hash redéfinit
    def __hash__(self):
        return hash(self._identifiant)
import pytest
from pathlib import Path

from Arc import Arc
from Graphe import Graphe
from Sommet import Sommet


# ==========================
# Tests des sommets
# ==========================

def test_sommet_conserve_son_identifiant_et_saffiche():
    sommet = Sommet("A")

    assert sommet.get_identifiant() == "A"
    assert str(sommet) == "A"


def test_sommet_refuse_un_identifiant_non_textuel():
    with pytest.raises(TypeError):
        Sommet(7)


def test_sommets_sont_egaux_selon_leur_identifiant():
    sommet_a1 = Sommet("A")
    sommet_a2 = Sommet("A")
    sommet_b = Sommet("B")

    assert sommet_a1 == sommet_a2
    assert sommet_a1 != sommet_b
    assert hash(sommet_a1) == hash(sommet_a2)


# ==========================
# Tests des arcs
# ==========================

def test_arc_conserve_ses_extremites_et_son_poids():
    origine = Sommet("A")
    destination = Sommet("B")
    arc = Arc(origine, destination, 4)

    assert arc.get_origine() == origine
    assert arc.get_destination() == destination
    assert arc.get_poids() == 4
    assert str(arc) == "A -> B (poids: 4)"


@pytest.mark.parametrize(
    ("origine", "destination"),
    [
        ("A", Sommet("B")),
        (Sommet("A"), "B"),
    ],
)
def test_arc_refuse_une_extremite_qui_n_est_pas_un_sommet(
    origine, destination
):
    with pytest.raises(TypeError):
        Arc(origine, destination, 4)


@pytest.mark.parametrize("poids", ["4", True])
def test_arc_refuse_un_poids_non_numerique(poids):
    with pytest.raises(TypeError):
        Arc(Sommet("A"), Sommet("B"), poids)


def test_arc_refuse_un_poids_negatif():
    with pytest.raises(ValueError):
        Arc(Sommet("A"), Sommet("B"), -1)


@pytest.mark.parametrize("poids", [0, 0.5])
def test_arc_accepte_un_poids_nul_ou_decimal(poids):
    arc = Arc(Sommet("A"), Sommet("B"), poids)

    assert arc.get_poids() == poids


def test_arcs_sont_egaux_selon_leur_origine_et_destination():
    origine = Sommet("A")
    destination = Sommet("B")

    arc_poids_4 = Arc(origine, destination, 4)
    arc_poids_9 = Arc(Sommet("A"), Sommet("B"), 9)
    arc_inverse = Arc(destination, origine, 4)

    assert arc_poids_4 == arc_poids_9
    assert arc_poids_4 != arc_inverse


def test_comparer_un_arc_a_un_autre_type_leve_type_error():
    arc = Arc(Sommet("A"), Sommet("B"), 4)

    with pytest.raises(TypeError):
        arc == "A -> B"


# ==========================
# Tests du graphe
# ==========================

def test_graphe_ajoute_un_sommet_et_refuse_son_doublon():
    graphe = Graphe()
    graphe.ajouter_sommet(Sommet("A"))

    with pytest.raises(ValueError, match="sommet A"):
        graphe.ajouter_sommet(Sommet("A"))


def test_graphe_refuse_un_objet_qui_n_est_pas_un_sommet():
    graphe = Graphe()

    with pytest.raises(TypeError):
        graphe.ajouter_sommet("A")


def test_graphe_ajoute_un_arc_entre_sommets_existants():
    graphe = Graphe()
    origine = Sommet("A")
    destination = Sommet("B")
    arc = Arc(origine, destination, 4)
    graphe.ajouter_sommet(origine)
    graphe.ajouter_sommet(destination)

    graphe.ajouter_arc(arc)

    assert graphe.get_arcs() == [arc]


@pytest.mark.parametrize(
    ("origine_presente", "destination_presente"),
    [
        (False, True),
        (True, False),
    ],
)
def test_graphe_refuse_un_arc_dont_une_extremite_est_absente(
    origine_presente, destination_presente
):
    graphe = Graphe()
    origine = Sommet("A")
    destination = Sommet("B")
    if origine_presente:
        graphe.ajouter_sommet(origine)
    if destination_presente:
        graphe.ajouter_sommet(destination)

    with pytest.raises(ValueError, match="présents dans le graphe"):
        graphe.ajouter_arc(Arc(origine, destination, 4))


def test_graphe_refuse_un_arc_avec_les_memes_extremites_meme_si_poids_different():
    graphe = Graphe()
    origine = Sommet("A")
    destination = Sommet("B")
    graphe.ajouter_sommet(origine)
    graphe.ajouter_sommet(destination)
    graphe.ajouter_arc(Arc(origine, destination, 4))

    with pytest.raises(ValueError) as erreur:
        graphe.ajouter_arc(Arc(origine, destination, 9))

    assert "A -> B (poids: 9)" in str(erreur.value)
    assert "A -> B (poids: 4)" in str(erreur.value)


def test_graphe_autorise_l_arc_inverse():
    graphe = Graphe()
    sommet_a = Sommet("A")
    sommet_b = Sommet("B")
    graphe.ajouter_sommet(sommet_a)
    graphe.ajouter_sommet(sommet_b)
    arc_ab = Arc(sommet_a, sommet_b, 4)
    arc_ba = Arc(sommet_b, sommet_a, 4)

    graphe.ajouter_arc(arc_ab)
    graphe.ajouter_arc(arc_ba)

    assert graphe.get_arcs() == [arc_ab, arc_ba]


def test_getters_renvoient_des_copies_des_listes():
    graphe = Graphe()
    sommet = Sommet("A")
    graphe.ajouter_sommet(sommet)

    sommets = graphe.get_sommets()
    arcs = graphe.get_arcs()
    sommets.clear()
    arcs.clear()

    assert graphe.get_sommets() == [sommet]
    assert graphe.get_arcs() == []


def test_graphe_s_affiche_avec_les_identifiants_et_les_arcs():
    graphe = Graphe()
    origine = Sommet("A")
    destination = Sommet("B")
    graphe.ajouter_sommet(origine)
    graphe.ajouter_sommet(destination)
    graphe.ajouter_arc(Arc(origine, destination, 4))

    representation = str(graphe)

    assert "A" in representation
    assert "B" in representation
    assert "A -> B (poids: 4)" in representation


# ==========================
# Tests du chargement depuis un fichier
# ==========================

def test_graphe_se_charge_depuis_un_fichier(tmp_path):
    fichier = tmp_path / "reseau.txt"
    fichier.write_text(
        "Sommets: A, B, C\n"
        "A;B;4\n"
        "B;C;2.0\n",
        encoding="utf-8",
    )

    graphe = Graphe()
    graphe.from_file(fichier)

    assert [sommet.get_identifiant() for sommet in graphe.get_sommets()] == [
        "A",
        "B",
        "C",
    ]
    assert [
        (
            arc.get_origine().get_identifiant(),
            arc.get_destination().get_identifiant(),
            arc.get_poids(),
        )
        for arc in graphe.get_arcs()
    ] == [
        ("A", "B", 4.0),
        ("B", "C", 2.0),
    ]


def test_from_file_accepte_un_poids_decimal(tmp_path):
    fichier = tmp_path / "poids_decimal.txt"
    fichier.write_text(
        "Sommets: A, B\nA;B;4.5\n",
        encoding="utf-8",
    )

    graphe = Graphe()
    graphe.from_file(fichier)

    assert graphe.get_arcs()[0].get_poids() == 4.5


def test_reseau_fourni_est_charge_exactement():
    chemin = Path(__file__).resolve().parents[1] / "src" / "data" / "reseau.txt"

    graphe = Graphe()
    graphe.from_file(chemin)

    assert [
        sommet.get_identifiant()
        for sommet in graphe.get_sommets()
    ] == ["A", "B", "C", "D", "E", "F", "G", "H"]
    assert [
        (
            arc.get_origine().get_identifiant(),
            arc.get_destination().get_identifiant(),
            arc.get_poids(),
        )
        for arc in graphe.get_arcs()
    ] == [
        ("A", "B", 4.0),
        ("A", "C", 2.0),
        ("C", "B", 1.0),
        ("B", "D", 5.0),
        ("C", "D", 8.0),
        ("C", "E", 10.0),
        ("D", "E", 2.0),
        ("D", "F", 6.0),
        ("E", "F", 3.0),
        ("F", "G", 1.0),
        ("B", "G", 15.0),
    ]


def test_from_file_refuse_un_fichier_inexistant(tmp_path):
    graphe = Graphe()
    fichier = tmp_path / "inexistant.txt"

    with pytest.raises(FileNotFoundError):
        graphe.from_file(fichier)


def test_from_file_refuse_un_fichier_vide(tmp_path):
    fichier = tmp_path / "vide.txt"
    fichier.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="Le fichier est vide"):
        Graphe().from_file(fichier)


def test_from_file_refuse_si_la_premiere_ligne_est_invalide(tmp_path):
    fichier = tmp_path / "format.txt"
    fichier.write_text("A, B, C\nA;B;4\n", encoding="utf-8")

    with pytest.raises(ValueError, match="première ligne"):
        Graphe().from_file(fichier)


@pytest.mark.parametrize(
    "ligne_arc",
    [
        "A;B",
        "A;B;texte",
    ],
)
def test_from_file_refuse_un_arc_mal_forme(tmp_path, ligne_arc):
    fichier = tmp_path / "format_arc.txt"
    fichier.write_text(
        f"Sommets: A, B\n{ligne_arc}\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="origine;destination;poids"):
        Graphe().from_file(fichier)


def test_from_file_refuse_un_poids_negatif(tmp_path):
    fichier = tmp_path / "poids_negatif.txt"
    fichier.write_text(
        "Sommets: A, B\nA;B;-4\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        Graphe().from_file(fichier)


@pytest.mark.parametrize(
    "ligne_arc",
    [
        "C;B;4",
        "A;C;4",
    ],
)
def test_from_file_refuse_une_extremite_inconnue(tmp_path, ligne_arc):
    fichier = tmp_path / "sommet_inconnu.txt"
    fichier.write_text(
        f"Sommets: A, B\n{ligne_arc}\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="sommets de l'arc"):
        Graphe().from_file(fichier)


# ==========================
# Tests de l'analyse du graphe
# ==========================

@pytest.fixture
def graphe_reseau():
    chemin = Path(__file__).resolve().parents[1] / "src" / "data" / "reseau.txt"
    graphe = Graphe()
    graphe.from_file(chemin)
    return graphe


@pytest.mark.parametrize(
    (
        "identifiant",
        "degre_entrant",
        "degre_sortant",
        "degre_total",
        "predecesseurs",
        "successeurs",
    ),
    [
        ("A", 0, 2, 2, [], ["B", "C"]),
        ("B", 2, 2, 4, ["A", "C"], ["D", "G"]),
        ("C", 1, 3, 4, ["A"], ["B", "D", "E"]),
        ("D", 2, 2, 4, ["B", "C"], ["E", "F"]),
        ("E", 2, 1, 3, ["C", "D"], ["F"]),
        ("F", 2, 1, 3, ["D", "E"], ["G"]),
        ("G", 2, 0, 2, ["B", "F"], []),
        ("H", 0, 0, 0, [], []),
    ],
)
def test_analyse_degres_et_voisins_du_sommet(
    graphe_reseau,
    identifiant,
    degre_entrant,
    degre_sortant,
    degre_total,
    predecesseurs,
    successeurs,
):
    sommet = Sommet(identifiant)

    assert graphe_reseau.degres_entrant(sommet) == degre_entrant
    assert graphe_reseau.degres_sortant(sommet) == degre_sortant
    assert graphe_reseau.degres_total(sommet) == degre_total
    assert sorted(
        voisin.get_identifiant()
        for voisin in graphe_reseau.predecesseurs(sommet)
    ) == sorted(predecesseurs)
    assert sorted(
        voisin.get_identifiant()
        for voisin in graphe_reseau.successeurs(sommet)
    ) == sorted(successeurs)


@pytest.mark.parametrize(
    "nom_methode",
    [
        "degres_entrant",
        "degres_sortant",
        "degres_total",
        "predecesseurs",
        "successeurs",
    ],
)
def test_analyse_refuse_un_sommet_absent_du_graphe(
    graphe_reseau, nom_methode
):
    methode = getattr(graphe_reseau, nom_methode)

    with pytest.raises(ValueError, match="n'est pas présent dans le graphe"):
        methode(Sommet("Z"))


@pytest.mark.parametrize(
    "nom_methode",
    [
        "degres_entrant",
        "degres_sortant",
        "degres_total",
        "predecesseurs",
        "successeurs",
    ],
)
def test_analyse_refuse_un_objet_qui_n_est_pas_un_sommet(
    graphe_reseau, nom_methode
):
    methode = getattr(graphe_reseau, nom_methode)

    with pytest.raises(TypeError, match="sommet doit être de type Sommet"):
        methode("A")


# ==========================
# Tests de recherche d'itinéraire
# ==========================

def test_shortest_path_retourne_le_chemin_minimal_et_son_cout(graphe_reseau):
    resultat = graphe_reseau.shortest_path(Sommet("A"), Sommet("G"))

    chemin, cout = resultat
    assert [sommet.get_identifiant() for sommet in chemin] == [
        "A",
        "C",
        "B",
        "D",
        "E",
        "F",
        "G",
    ]
    assert cout == 14


def test_shortest_path_retourne_none_sans_chemin(graphe_reseau):
    assert graphe_reseau.shortest_path(Sommet("H"), Sommet("A")) is None


def test_shortest_path_retourne_depart_si_depart_et_arrivee_sont_identiques(
    graphe_reseau,
):
    chemin, cout = graphe_reseau.shortest_path(Sommet("A"), Sommet("A"))

    assert [sommet.get_identifiant() for sommet in chemin] == ["A"]
    assert cout == 0


@pytest.mark.parametrize(
    ("depart", "arrivee"),
    [
        ("A", Sommet("G")),
        (Sommet("A"), "G"),
    ],
)
def test_shortest_path_refuse_un_argument_qui_n_est_pas_un_sommet(
    graphe_reseau, depart, arrivee
):
    with pytest.raises(TypeError):
        graphe_reseau.shortest_path(depart, arrivee)


@pytest.mark.parametrize(
    ("depart", "arrivee"),
    [
        (Sommet("Z"), Sommet("A")),
        (Sommet("A"), Sommet("Z")),
    ],
)
def test_shortest_path_refuse_un_sommet_absent_du_graphe(
    graphe_reseau, depart, arrivee
):
    with pytest.raises(ValueError, match="n'est pas présent dans le graphe"):
        graphe_reseau.shortest_path(depart, arrivee)


def test_shortest_path_gere_les_distances_egales_sans_comparer_les_sommets():
    graphe = Graphe()
    sommets = {nom: Sommet(nom) for nom in ("A", "B", "C", "D")}
    for sommet in sommets.values():
        graphe.ajouter_sommet(sommet)

    graphe.ajouter_arc(Arc(sommets["A"], sommets["B"], 1))
    graphe.ajouter_arc(Arc(sommets["A"], sommets["C"], 1))
    graphe.ajouter_arc(Arc(sommets["B"], sommets["D"], 2))
    graphe.ajouter_arc(Arc(sommets["C"], sommets["D"], 2))

    chemin, cout = graphe.shortest_path(sommets["A"], sommets["D"])

    assert [sommet.get_identifiant() for sommet in chemin] == ["A", "B", "D"]
    assert cout == 3


def test_shortest_path_avoiding_trouve_le_meilleur_chemin_sans_interdit(
    graphe_reseau,
):
    resultat = graphe_reseau.shortest_path_avoiding(
        Sommet("A"), Sommet("G"), Sommet("C")
    )

    chemin, cout = resultat
    identifiants = [sommet.get_identifiant() for sommet in chemin]
    assert identifiants == ["A", "B", "D", "E", "F", "G"]
    assert "C" not in identifiants
    assert cout == 15


def test_shortest_path_avoiding_retourne_none_sans_chemin():
    graphe = Graphe()
    a, b, c = Sommet("A"), Sommet("B"), Sommet("C")
    for sommet in (a, b, c):
        graphe.ajouter_sommet(sommet)
    graphe.ajouter_arc(Arc(a, b, 1))
    graphe.ajouter_arc(Arc(b, c, 1))

    assert graphe.shortest_path_avoiding(a, c, b) is None


@pytest.mark.parametrize("extremite", ["depart", "arrivee"])
def test_shortest_path_avoiding_refuse_interdit_en_extremite(
    graphe_reseau, extremite
):
    depart = Sommet("A")
    arrivee = Sommet("G")
    interdit = depart if extremite == "depart" else arrivee

    with pytest.raises(ValueError, match="départ ou l'arrivée"):
        graphe_reseau.shortest_path_avoiding(depart, arrivee, interdit)


def test_shortest_path_avoiding_ne_modifie_pas_le_graphe(graphe_reseau):
    sommets_avant = graphe_reseau.get_sommets()
    arcs_avant = graphe_reseau.get_arcs()

    graphe_reseau.shortest_path_avoiding(
        Sommet("A"), Sommet("G"), Sommet("C")
    )

    assert graphe_reseau.get_sommets() == sommets_avant
    assert graphe_reseau.get_arcs() == arcs_avant


# ==========================
# Tests de l'intersection
# ==========================

def test_intersection_ne_garde_que_les_sommets_et_arcs_communs():
    graphe_1 = Graphe()
    graphe_2 = Graphe()

    sommets_1 = {nom: Sommet(nom) for nom in ("A", "B", "C")}
    sommets_2 = {nom: Sommet(nom) for nom in ("A", "B", "C", "D")}
    for sommet in sommets_1.values():
        graphe_1.ajouter_sommet(sommet)
    for sommet in sommets_2.values():
        graphe_2.ajouter_sommet(sommet)

    arc_commun = Arc(sommets_1["A"], sommets_1["B"], 2.5)
    graphe_1.ajouter_arc(arc_commun)
    graphe_1.ajouter_arc(Arc(sommets_1["B"], sommets_1["C"], 4))

    graphe_2.ajouter_arc(Arc(sommets_2["A"], sommets_2["B"], 2.5))
    graphe_2.ajouter_arc(Arc(sommets_2["B"], sommets_2["C"], 3))
    graphe_2.ajouter_arc(Arc(sommets_2["C"], sommets_2["B"], 4))
    graphe_2.ajouter_arc(Arc(sommets_2["C"], sommets_2["D"], 1))

    intersection = graphe_1.intersection(graphe_2)

    assert [
        sommet.get_identifiant()
        for sommet in intersection.get_sommets()
    ] == ["A", "B", "C"]
    assert [
        (
            arc.get_origine().get_identifiant(),
            arc.get_destination().get_identifiant(),
            arc.get_poids(),
        )
        for arc in intersection.get_arcs()
    ] == [("A", "B", 2.5)]
    assert intersection is not graphe_1
    assert intersection.get_arcs()[0] is not arc_commun


def test_intersection_ne_modifie_pas_les_graphes_sources():
    graphe_1 = Graphe()
    graphe_2 = Graphe()
    a1, b1 = Sommet("A"), Sommet("B")
    a2, b2 = Sommet("A"), Sommet("B")
    for sommet in (a1, b1):
        graphe_1.ajouter_sommet(sommet)
    for sommet in (a2, b2):
        graphe_2.ajouter_sommet(sommet)
    graphe_1.ajouter_arc(Arc(a1, b1, 2))
    graphe_2.ajouter_arc(Arc(a2, b2, 2))
    sommets_1_avant = graphe_1.get_sommets()
    arcs_1_avant = graphe_1.get_arcs()
    sommets_2_avant = graphe_2.get_sommets()
    arcs_2_avant = graphe_2.get_arcs()

    graphe_1.intersection(graphe_2)

    assert graphe_1.get_sommets() == sommets_1_avant
    assert graphe_1.get_arcs() == arcs_1_avant
    assert graphe_2.get_sommets() == sommets_2_avant
    assert graphe_2.get_arcs() == arcs_2_avant


def test_intersection_refuse_un_objet_qui_n_est_pas_un_graphe():
    with pytest.raises(TypeError):
        Graphe().intersection("pas un graphe")

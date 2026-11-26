from main import Main


def test_main_demontre_les_parties_a_e_et_signale_le_bonus_absent(capsys):
    Main().executer()

    sortie = capsys.readouterr().out
    for partie in ("A", "B", "C", "D", "E", "F"):
        assert f"Partie {partie}" in sortie

    assert "Doublon refusé comme attendu" in sortie
    assert "8 sommets et 11 arcs" in sortie
    assert "H : degrés entrant=0, sortant=0, total=0" in sortie
    assert "A -> C -> B -> D -> E -> F -> G" in sortie
    assert "Coût : 14.0" in sortie
    assert "Aucun chemin de H à A." in sortie
    assert "A -> B -> D -> E -> F -> G" in sortie
    assert "Coût : 15.0" in sortie
    assert "Aucune fonctionnalité bonus" in sortie

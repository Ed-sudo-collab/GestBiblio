from stockage import charger


def test_charger_fichier_absent_renvoie_liste_vide(tmp_path):
    fichier = tmp_path / "absent.json"
    assert charger(fichier) == []

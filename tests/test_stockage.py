from stockage import charger, sauvegarder


def test_charger_fichier_absent_renvoie_liste_vide(tmp_path):
    fichier = tmp_path / "absent.json"
    assert charger(fichier) == []


def test_sauvegarder_et_relire_json_avec_accents(tmp_path):
    fichier = tmp_path / "data" / "livres.json"
    donnees = [{"id": 1, "titre": "Étranger à Ouagadougou", "auteur": "Amélie"}]

    sauvegarder(fichier, donnees)

    assert charger(fichier) == donnees

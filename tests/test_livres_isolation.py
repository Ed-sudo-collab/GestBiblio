import livres


def _preparer_fichier_livres(tmp_path, monkeypatch, contenu_initial=None):
    fichier_test = tmp_path / "livres.json"
    if contenu_initial is not None:
        fichier_test.write_text(contenu_initial, encoding="utf-8")
    monkeypatch.setattr(livres, "FICHIER", str(fichier_test))
    return str(fichier_test)


def test_ajouter_et_lister_livres(tmp_path, monkeypatch):
    fichier = _preparer_fichier_livres(tmp_path, monkeypatch)

    livre = livres.ajouter_livre("Histoire du Faso", "Babacar Leye", 2018, fichier=fichier)
    assert livre["id"] == 1
    assert livre["titre"] == "Histoire du Faso"
    assert livre["auteur"] == "Babacar Leye"
    assert livre["annee"] == 2018

    liste = livres.lister_livres(fichier=fichier)
    assert len(liste) == 1
    assert liste[0]["titre"] == "Histoire du Faso"


def test_rechercher_par_titre_et_auteur(tmp_path, monkeypatch):
    fichier = _preparer_fichier_livres(tmp_path, monkeypatch)

    livres.ajouter_livre("Mémoires de Ouaga", "Ghislain Zongo", 2020, fichier=fichier)
    livres.ajouter_livre("Initiation à Python", "Lamine Zare", 2022, fichier=fichier)

    res_titre = livres.rechercher_par_titre("python", fichier=fichier)
    assert len(res_titre) == 1
    assert res_titre[0]["titre"] == "Initiation à Python"

    res_auteur = livres.rechercher_par_auteur("zongo", fichier=fichier)
    assert len(res_auteur) == 1
    assert res_auteur[0]["auteur"] == "Ghislain Zongo"


def test_recherche_sans_resultat(tmp_path, monkeypatch):
    fichier = _preparer_fichier_livres(tmp_path, monkeypatch)

    livres.ajouter_livre("Atlas des Savanes", "Babacar Leye", 2019, fichier=fichier)

    assert livres.rechercher_par_titre("Inexistant", fichier=fichier) == []
    assert livres.rechercher_par_auteur("Lamine Zare", fichier=fichier) == []

import stats


def test_livres_plus_empruntes(monkeypatch):
    monkeypatch.setattr(
        stats,
        "lister_livres",
        lambda: [
            {"id": 1, "titre": "Livre A", "auteur": "Auteur A"},
            {"id": 2, "titre": "Livre B", "auteur": "Auteur B"},
        ],
    )
    monkeypatch.setattr(
        stats,
        "charger",
        lambda fichier: [
            {"livre_id": 2, "membre_id": 1},
            {"livre_id": 2, "membre_id": 2},
            {"livre_id": 1, "membre_id": 1},
        ],
    )

    classement = stats.livres_plus_empruntes()

    assert [livre["id"] for livre in classement] == [2, 1]
    assert classement[0]["nombre_emprunts"] == 2
    assert classement[1]["nombre_emprunts"] == 1


def test_membres_plus_actifs(monkeypatch):
    monkeypatch.setattr(
        stats,
        "lister_membres",
        lambda: [
            {"id": 1, "nom": "Zerbo", "prenom": "Judicael"},
            {"id": 2, "nom": "Kabore", "prenom": "Edson"},
        ],
    )
    monkeypatch.setattr(
        stats,
        "charger",
        lambda fichier: [
            {"livre_id": 1, "membre_id": 2},
            {"livre_id": 2, "membre_id": 2},
            {"livre_id": 3, "membre_id": 1},
        ],
    )

    classement = stats.membres_plus_actifs()

    assert [membre["id"] for membre in classement] == [2, 1]
    assert classement[0]["nombre_emprunts"] == 2
    assert classement[1]["nombre_emprunts"] == 1


def test_taux_occupation_sans_livre(monkeypatch):
    monkeypatch.setattr(stats, "lister_livres", lambda: [])

    assert stats.taux_occupation() == 0


def test_taux_occupation_avec_livres_empruntes(monkeypatch):
    monkeypatch.setattr(
        stats,
        "lister_livres",
        lambda: [
            {"id": 1, "disponible": False},
            {"id": 2, "disponible": True},
            {"id": 3, "disponible": False},
            {"id": 4, "disponible": True},
        ],
    )

    assert stats.taux_occupation() == 50

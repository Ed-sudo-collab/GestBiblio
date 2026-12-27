import emprunts
import livres
import membres


def test_emprunter_puis_rendre(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    livre = livres.ajouter_livre("Sous l'orage", "Seydou Badian", 1957)
    membre = membres.inscrire_membre("Sawadogo", "Ali", "ali@exemple.bf")

    emprunt = emprunts.emprunter(livre["id"], membre["id"])
    assert emprunt is not None
    assert livres.lister_livres()[0]["disponible"] is False

    assert emprunts.rendre(emprunt["id"]) is not None
    assert livres.lister_livres()[0]["disponible"] is True
    assert emprunts.rendre(emprunt["id"]) is None

def test_refuser_un_livre_deja_emprunte(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    livre = livres.ajouter_livre("Sous l'orage", "Seydou Badian", 1957)
    membre = membres.inscrire_membre("Sawadogo", "Ali", "ali@exemple.bf")

    assert emprunts.emprunter(livre["id"], membre["id"]) is not None
    assert emprunts.emprunter(livre["id"], membre["id"]) is None
    assert len(emprunts.lister_emprunts_en_cours()) == 1
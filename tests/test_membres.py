import tempfile
import unittest
from pathlib import Path

from membres import (
    inscrire_membre,
    lister_membres,
    modifier_membre,
    desinscrire_membre,
)

class TestInscrireListerMembre(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.fichier = str(Path(self.dossier.name) / "membres.json")
        Path(self.fichier).write_text("[]", encoding="utf-8")

    def test_inscrire_un_membre(self):
        membre = inscrire_membre(
            "OUEDRAOGO", "Murielle", "murielle@example.com",
            self.fichier
        )

        self.assertEqual(membre["id"], 1)
        self.assertEqual(membre["nom"], "OUEDRAOGO")
        self.assertEqual(membre["prenom"], "Murielle")
        self.assertEqual(membre["email"], "murielle@example.com")
        self.assertTrue(membre["actif"])

    def test_lister_les_membres(self):
        inscrire_membre(
            "OUEDRAOGO", "Murielle", "murielle@example.com",
            self.fichier
        )

        membres = lister_membres(self.fichier)

        self.assertEqual(len(membres), 1)
        self.assertEqual(membres[0]["prenom"], "Murielle")

class TestModifierDesinscrireMembre(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.fichier = str(Path(self.dossier.name) / "membres.json")
        Path(self.fichier).write_text("[]", encoding="utf-8")
        self.membre = inscrire_membre(
            "OUEDRAOGO", "Murielle", "murielle@example.com",
            self.fichier
        )

    def test_modifier_un_membre(self):
        modifier_membre(
            self.membre["id"], nom="TRAORE", fichier=self.fichier
        )
        membres = lister_membres(self.fichier)
        self.assertEqual(membres[0]["nom"], "TRAORE")

    def test_modifier_id_inexistant(self):
        self.assertIsNone(
            modifier_membre(999, nom="X", fichier=self.fichier)
        )

    def test_desinscrire_un_membre(self):
        self.assertTrue(
            desinscrire_membre(self.membre["id"], self.fichier)
        )
        self.assertFalse(lister_membres(self.fichier)[0]["actif"])

    def test_desinscrire_membre_inexistant(self):
        self.assertFalse(desinscrire_membre(999, self.fichier))

    def test_desinscrire_deux_fois(self):
        desinscrire_membre(self.membre["id"], self.fichier)
        self.assertFalse(
            desinscrire_membre(self.membre["id"], self.fichier)
        )
class TestModifierDesinscrireMembre(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.fichier = str(Path(self.dossier.name) / "membres.json")
        Path(self.fichier).write_text("[]", encoding="utf-8")
        self.membre = inscrire_membre(
            "OUEDRAOGO", "Murielle", "murielle@example.com",
            self.fichier
        )

    def test_modifier_un_membre(self):
        modifier_membre(
            self.membre["id"], nom="TRAORE", fichier=self.fichier
        )
        membres = lister_membres(self.fichier)
        self.assertEqual(membres[0]["nom"], "TRAORE")

    def test_modifier_id_inexistant(self):
        self.assertIsNone(
            modifier_membre(999, nom="X", fichier=self.fichier)
        )

    def test_desinscrire_un_membre(self):
        self.assertTrue(
            desinscrire_membre(self.membre["id"], self.fichier)
        )
        self.assertFalse(lister_membres(self.fichier)[0]["actif"])

    def test_desinscrire_membre_inexistant(self):
        self.assertFalse(desinscrire_membre(999, self.fichier))

    def test_desinscrire_deux_fois(self):
        desinscrire_membre(self.membre["id"], self.fichier)
        self.assertFalse(
            desinscrire_membre(self.membre["id"], self.fichier)
        )
if __name__ == "__main__":
    unittest.main()
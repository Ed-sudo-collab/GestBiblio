import tempfile
import unittest
from pathlib import Path

from membres import inscrire_membre


class TestInscriptionMembre(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.fichier = str(Path(self.dossier.name) / "membres.json")
        Path(self.fichier).write_text("[]", encoding="utf-8")

    def test_refuser_email_vide(self):
        with self.assertRaisesRegex(
            ValueError, "L'adresse e-mail est obligatoire."
        ):
            inscrire_membre(
                "OUEDRAOGO", "Murielle", "", self.fichier
            )

    def test_refuser_email_absent(self):
        with self.assertRaises(ValueError):
            inscrire_membre(
                "OUEDRAOGO", "Murielle", None, self.fichier
            )

    def test_accepter_email_valide(self):
        membre = inscrire_membre(
            "OUEDRAOGO", "Murielle",
            "murielle@example.com", self.fichier
        )
        self.assertEqual(membre["email"], "murielle@example.com")


if __name__ == "__main__":
    unittest.main()
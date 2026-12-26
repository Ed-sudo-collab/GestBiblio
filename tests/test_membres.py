import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from membres import (
    inscrire_membre,
    modifier_membre,
    desinscrire_membre,
)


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

    def test_modifier_membre_inconnu(self):
        sortie = StringIO()

        with redirect_stdout(sortie):
            resultat = modifier_membre(999, nom="Inconnu", fichier=self.fichier)

        self.assertIsNone(resultat)
        self.assertIn("Membre introuvable.", sortie.getvalue())

    def test_desinscrire_membre_inconnu(self):
        sortie = StringIO()

        with redirect_stdout(sortie):
            resultat = desinscrire_membre(999, fichier=self.fichier)

        self.assertFalse(resultat)
        self.assertIn("Membre introuvable.", sortie.getvalue())


if __name__ == "__main__":
    unittest.main()
import tempfile
import unittest
from pathlib import Path

from livres import ajouter_livre, lister_livres, modifier_livre, supprimer_livre


class TestModifierSupprimerLivre(unittest.TestCase):
    def setUp(self):
        # Fichier temporaire : les vraies données ne sont jamais touchées
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.fichier = str(Path(self.dossier.name) / "livres.json")
        Path(self.fichier).write_text("[]", encoding="utf-8")
        self.livre = ajouter_livre("Titre", "Auteur", 2000, self.fichier)

    def test_modifier_un_livre(self):
        modifier_livre(self.livre["id"], titre="Nouveau", fichier=self.fichier)
        self.assertEqual(lister_livres(self.fichier),
                         [{**self.livre, "titre": "Nouveau"}])

    def test_modifier_id_inexistant(self):
        self.assertIsNone(modifier_livre(999, titre="X", fichier=self.fichier))
        self.assertEqual(lister_livres(self.fichier), [self.livre])

    def test_supprimer_un_livre(self):
        self.assertTrue(supprimer_livre(self.livre["id"], self.fichier))
        self.assertEqual(lister_livres(self.fichier), [])

    def test_supprimer_id_inexistant(self):
        self.assertFalse(supprimer_livre(999, self.fichier))
        self.assertEqual(lister_livres(self.fichier), [self.livre])


if __name__ == "__main__":
    unittest.main()

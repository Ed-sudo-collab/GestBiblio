from livres import lister_livres


def calculer_taux_occupation():
    """Calcule le pourcentage de livres actuellement empruntés."""
    livres = lister_livres()
    total = len(livres)

    if total == 0:
        return 0

    empruntes = sum(1 for livre in livres if not livre["disponible"])

    return (empruntes / total) * 100
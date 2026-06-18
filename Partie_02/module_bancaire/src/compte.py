# compte.py – Classe CompteBancaire

from .exceptions import MontantInvalideError, SoldeInsuffisantError


def _valider_montant(montant):
    """
    Vérifie qu'un montant est numérique et strictement positif.
    Lève MontantInvalideError dans le cas contraire.
    Règle métier centrale : aucune opération sur montant <= 0 ou non numérique.
    """
    if not isinstance(montant, (int, float)):
        raise MontantInvalideError(montant)
    if montant <= 0:
        raise MontantInvalideError(montant)


class CompteBancaire:
    """
    Représente un compte bancaire simple avec dépôt, retrait et consultation.
    Le solde initial ne peut pas être négatif (règle métier).
    """

    def __init__(self, titulaire: str, solde_initial: float = 0.0):
        # Validation du solde initial : ne peut pas être négatif
        if not isinstance(solde_initial, (int, float)) or solde_initial < 0:
            raise MontantInvalideError(solde_initial)
        self.titulaire = titulaire
        self.solde = float(solde_initial)

    def deposer(self, montant: float) -> None:
        """Ajoute `montant` au solde. Le montant doit être strictement positif."""
        _valider_montant(montant)
        self.solde += montant

    def retirer(self, montant: float) -> None:
        """
        Retire `montant` du solde.
        Lève SoldeInsuffisantError si le solde est insuffisant.
        """
        _valider_montant(montant)
        if montant > self.solde:
            raise SoldeInsuffisantError(self.solde, montant)
        self.solde -= montant

    def consulter_solde(self) -> float:
        """Retourne le solde actuel (sans affichage)."""
        return self.solde

    def afficher(self) -> dict:
        """Retourne un dictionnaire décrivant l'état du compte."""
        return {
            "titulaire": self.titulaire,
            "solde": self.solde,
        }

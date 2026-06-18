# exceptions.py – Exceptions métier du module bancaire


class MontantInvalideError(Exception):
    """
    Levée lorsqu'un montant fourni n'est pas utilisable :
    - non numérique
    - nul (0)
    - négatif
    """

    def __init__(self, montant):
        super().__init__(
            f"Montant invalide : '{montant}'. "
            "Le montant doit être un nombre strictement positif."
        )
        self.montant = montant


class SoldeInsuffisantError(Exception):
    """
    Levée lorsqu'un retrait demandé dépasse le solde disponible.
    """

    def __init__(self, solde_actuel, montant_demande):
        super().__init__(
            f"Solde insuffisant : solde disponible = {solde_actuel:.2f} €, "
            f"montant demandé = {montant_demande:.2f} €."
        )
        self.solde_actuel = solde_actuel
        self.montant_demande = montant_demande

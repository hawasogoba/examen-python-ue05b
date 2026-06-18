# tests/test_compte.py – Tests unitaires du module bancaire

import sys
import os
import pytest

# Ajout du répertoire parent au path pour permettre l'import du package src/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.compte import CompteBancaire
from src.exceptions import MontantInvalideError, SoldeInsuffisantError


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def compte():
    """Compte de base réutilisable dans les tests."""
    return CompteBancaire(titulaire="Alice", solde_initial=100.0)


# ---------------------------------------------------------------------------
# Tests – Création du compte
# ---------------------------------------------------------------------------

def test_creation_compte_valide():
    c = CompteBancaire("Alice", 200.0)
    assert c.titulaire == "Alice"
    assert c.solde == 200.0


def test_creation_solde_nul_autorise():
    """Un solde initial de 0 est autorisé (pas strictement positif requis pour l'ouverture)."""
    c = CompteBancaire("Bob", 0.0)
    assert c.solde == 0.0


def test_creation_solde_negatif_interdit():
    """Le solde initial ne peut pas être négatif."""
    with pytest.raises(MontantInvalideError):
        CompteBancaire("Charlie", -50.0)


# ---------------------------------------------------------------------------
# Tests – Dépôt
# ---------------------------------------------------------------------------

def test_depot_augmente_solde(compte):
    """Un dépôt valide doit augmenter le solde du montant exact."""
    compte.deposer(50.0)
    assert compte.solde == 150.0


def test_depot_montant_nul_interdit(compte):
    with pytest.raises(MontantInvalideError):
        compte.deposer(0)


def test_depot_montant_negatif_interdit(compte):
    with pytest.raises(MontantInvalideError):
        compte.deposer(-10.0)


def test_depot_montant_non_numerique_interdit(compte):
    with pytest.raises(MontantInvalideError):
        compte.deposer("cent")


# ---------------------------------------------------------------------------
# Tests – Retrait
# ---------------------------------------------------------------------------

def test_retrait_diminue_solde(compte):
    """Un retrait valide doit diminuer le solde du montant exact."""
    compte.retirer(40.0)
    assert compte.solde == 60.0


def test_retrait_solde_insuffisant(compte):
    """Un retrait supérieur au solde doit lever SoldeInsuffisantError."""
    with pytest.raises(SoldeInsuffisantError):
        compte.retirer(200.0)


def test_retrait_montant_nul_interdit(compte):
    with pytest.raises(MontantInvalideError):
        compte.retirer(0)


def test_retrait_montant_negatif_interdit(compte):
    with pytest.raises(MontantInvalideError):
        compte.retirer(-5.0)


def test_retrait_exactement_solde_disponible(compte):
    """On doit pouvoir retirer exactement le solde disponible."""
    compte.retirer(100.0)
    assert compte.solde == 0.0


# ---------------------------------------------------------------------------
# Tests – Consultation et affichage
# ---------------------------------------------------------------------------

def test_consulter_solde(compte):
    assert compte.consulter_solde() == 100.0


def test_afficher_retourne_dict(compte):
    result = compte.afficher()
    assert isinstance(result, dict)
    assert result["titulaire"] == "Alice"
    assert result["solde"] == 100.0


# ---------------------------------------------------------------------------
# Tests – Enchaînement d'opérations
# ---------------------------------------------------------------------------

def test_sequence_depot_retrait(compte):
    compte.deposer(200.0)
    compte.retirer(50.0)
    assert compte.consulter_solde() == 250.0


# ---------------------------------------------------------------------------
# Marqueur pytest – Test ignoré volontairement
# ---------------------------------------------------------------------------

@pytest.mark.skip(reason="Fonctionnalité de virement non encore implémentée")
def test_virement_entre_comptes():
    """
    Ce test est marqué skip car la méthode virer() n'existe pas encore.
    Il documente une fonctionnalité à venir : transférer un montant d'un
    compte à un autre de manière atomique.
    """
    source = CompteBancaire("Alice", 500.0)
    destination = CompteBancaire("Bob", 100.0)
    # source.virer(destination, 200.0)
    assert source.solde == 300.0
    assert destination.solde == 300.0

# module_bancaire – README

## Présentation

Mini-module Python de gestion de compte bancaire, conçu comme un package autonome.  
Il illustre la POO, les exceptions personnalisées et les tests unitaires avec pytest.

## Structure

```
module_bancaire/
├── src/
│   ├── __init__.py       # rend src/ importable comme package
│   ├── compte.py         # classe CompteBancaire + fonction de validation interne
│   └── exceptions.py     # MontantInvalideError, SoldeInsuffisantError
└── tests/
    └── test_compte.py    # tests unitaires pytest
```

## Choix techniques

- **Séparation exceptions / logique métier** : les exceptions métier sont isolées dans `exceptions.py` pour pouvoir être importées indépendamment (par d'autres modules ou les tests).
- **Fonction `_valider_montant` privée** : factorise la règle de validation commune aux dépôts et retraits, évite la duplication.
- **`float(solde_initial)` dans `__init__`** : garantit un type homogène même si l'appelant passe un `int`.
- **Pas de `print()` dans les méthodes métier** : conformément aux consignes, l'affichage est délégué à un éventuel `main.py`.

## Commandes

```bash
# Depuis le répertoire module_bancaire/
pytest tests/ -v
```

## Note sur la régression simulée

Si la méthode `retirer()` était modifiée par erreur pour **ajouter** le montant au lieu de le soustraire (ex. `self.solde += montant` au lieu de `self.solde -= montant`), le test `test_retrait_diminue_solde` échouerait immédiatement : il vérifie qu'après un retrait de 40 € sur un solde de 100 €, le solde vaut 60 €, alors qu'il vaudrait 140 €. De plus, `test_retrait_solde_insuffisant` passerait à tort, car le solde augmenterait au lieu de déclencher `SoldeInsuffisantError`. Ces deux tests ensemble détectent la régression de façon certaine.

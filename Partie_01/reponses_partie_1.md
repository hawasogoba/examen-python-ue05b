# Partie 1 – Réponses aux questions de cours

---

## 1. Différence entre programmation procédurale et programmation orientée objet

La **programmation procédurale** organise le code en une suite d'instructions et de fonctions qui manipulent des données séparées. Le flux d'exécution est linéaire : on appelle des fonctions les unes après les autres.

La **programmation orientée objet (POO)** organise le code autour d'**objets** qui regroupent à la fois des données (attributs) et des comportements (méthodes). Elle favorise l'encapsulation, la réutilisabilité et la modélisation de concepts du monde réel.

*Exemple : en procédural on écrit `deposer(compte, montant)` ; en POO on écrit `compte.deposer(montant)`.*

---

## 2. Différence entre une classe et un objet

Une **classe** est un **moule** ou un plan de construction : elle définit la structure (attributs) et les comportements (méthodes) communs à un ensemble d'entités.

Un **objet** est une **instance concrète** d'une classe, créée en mémoire à l'exécution. On peut créer autant d'objets que nécessaire à partir d'une même classe.

```python
class CompteBancaire:       # ← classe (le moule)
    ...

compte1 = CompteBancaire()  # ← objet (une instance concrète)
compte2 = CompteBancaire()  # ← un autre objet indépendant
```

---

## 3. Différence entre un attribut et une méthode

Un **attribut** est une **variable** attachée à un objet : il stocke une valeur qui décrit l'état de l'objet (ex. `self.solde`, `self.titulaire`).

Une **méthode** est une **fonction** définie à l'intérieur d'une classe : elle décrit un comportement que l'objet peut effectuer et a accès à ses attributs via `self` (ex. `self.deposer(montant)`).

---

## 4. Rôle de `__init__` et `self`

- **`__init__`** est le **constructeur** de la classe : il est appelé automatiquement lors de la création d'un objet (`MonObjet()`). Il sert à initialiser les attributs de l'instance avec les valeurs passées en paramètres.

- **`self`** est une **référence à l'instance courante** : il permet à chaque méthode d'accéder aux attributs et aux autres méthodes de *cet* objet précis, et non d'un autre. Python le passe automatiquement en premier argument de chaque méthode.

```python
class CompteBancaire:
    def __init__(self, titulaire, solde_initial):
        self.titulaire = titulaire   # attribut propre à cette instance
        self.solde = solde_initial
```

---

## 5. Différence entre un module et un package Python

Un **module** est un **fichier `.py`** unique contenant des fonctions, classes et variables importables (`import compte`).

Un **package** est un **répertoire** contenant plusieurs modules et un fichier `__init__.py` (qui peut être vide). Il permet d'organiser le code en sous-ensembles cohérents et d'éviter les conflits de noms.

```
module_bancaire/          ← package
├── __init__.py
├── compte.py             ← module
└── exceptions.py         ← module
```

---

## 6. Les quatre opérations CRUD et leur méthode HTTP

| Opération | Signification | Méthode HTTP |
|-----------|--------------|--------------|
| **C**reate | Créer une ressource | `POST` |
| **R**ead | Lire / consulter | `GET` |
| **U**pdate | Modifier | `PUT` (ou `PATCH`) |
| **D**elete | Supprimer | `DELETE` |

---

## 7. Rôle de `schemas.py`, `services.py` et `models.py` dans une API structurée

- **`models.py`** : définit la **structure de la base de données** via SQLAlchemy (les tables et colonnes). C'est la couche de persistance.

- **`schemas.py`** : définit les **structures de données échangées avec l'extérieur** via Pydantic (ce que le client envoie et ce que l'API retourne). Il valide et sérialise les données automatiquement.

- **`services.py`** : contient la **logique métier** pure (calculs, règles, accès à la base via les modèles). Séparer cette couche des routes permet de la tester indépendamment et de la réutiliser.

Cette séparation respecte le principe de **responsabilité unique** : chaque fichier a un rôle clairement délimité.

---

## 8. Test unitaire et régression

Un **test unitaire** est un test automatisé qui vérifie le comportement d'une **unité isolée** du code (une fonction, une méthode, une classe) dans différents cas : cas nominal, cas limites, cas d'erreur. Il doit être rapide, indépendant et reproductible.

Une **régression** est un bug introduit dans du code **qui fonctionnait correctement auparavant**, généralement lors d'une modification ou d'un refactoring. Les tests unitaires servent précisément à détecter les régressions : si un test qui passait échoue après une modification, c'est une régression.

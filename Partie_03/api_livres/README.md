# api_livres – README

## Présentation

API REST de gestion de livres développée avec **FastAPI**, **SQLAlchemy** et **SQLite**.  
Elle expose les opérations CRUD complètes et un endpoint de statut éditorial.

## Structure

```
api_livres/
├── requirements.txt
├── src/
│   ├── __init__.py    # rend src/ importable
│   ├── main.py        # point d'entrée FastAPI, création des tables
│   ├── database.py    # moteur SQLAlchemy, session, classe Base
│   ├── models.py      # modèle SQLAlchemy Book (table books)
│   ├── schemas.py     # schémas Pydantic (BookCreate, BookResponse, BookStatus)
│   ├── services.py    # logique métier pure (CRUD + compute_status)
│   └── routes.py      # routes FastAPI (dépendances, codes HTTP, bonus)
└── tests/
    └── test_books.py  # tests avec TestClient + base SQLite en mémoire
```

## Choix techniques

- **SQLite en mémoire pour les tests** : chaque test repart d'un état vierge grâce au fixture `autouse=True` qui recrée les tables. Cela garantit l'isolation totale entre les tests sans nécessiter de nettoyage manuel.
- **`dependency_overrides`** : FastAPI permet de remplacer `get_db` par une version de test pointant vers la base en mémoire, sans modifier le code de production.
- **Séparation `services.py` / `routes.py`** : `compute_status` et les fonctions CRUD sont testables sans lancer l'application ni la base.
- **Pydantic v2** : utilisation de `model_config = {"from_attributes": True}` (remplace `orm_mode = True` de Pydantic v1) et `model_dump()` (remplace `dict()`).
- **Code HTTP 204** pour `DELETE` : conforme à REST (pas de corps de réponse).

## Commandes

```bash
# Installation des dépendances
pip install -r requirements.txt

# Lancer l'API (depuis le dossier api_livres/)
uvicorn src.main:app --reload

# Documentation interactive disponible sur :
# http://127.0.0.1:8000/docs

# Lancer les tests
pytest tests/ -v
```

## Routes disponibles

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Health check |
| POST | `/books` | Créer un livre (201) |
| GET | `/books` | Lister tous les livres |
| GET | `/books/{id}` | Obtenir un livre (404 si absent) |
| PUT | `/books/{id}` | Modifier un livre (404 si absent) |
| DELETE | `/books/{id}` | Supprimer un livre (204 / 404) |
| GET | `/books/{id}/status` | Statut éditorial |
| GET | `/books/top` | **[BONUS]** Livres recommandés (rating >= 4) |
| GET | `/books/search?author=...` | **[BONUS]** Recherche par auteur |

## Note sur la régression simulée

Si la fonction `compute_status` était modifiée par erreur en inversant les seuils (par exemple `rating >= 2` testé avant `rating >= 4`), un livre noté 5 retournerait `"average"` au lieu de `"recommended"`. Le test `test_compute_status_recommended` détecterait immédiatement cette régression en vérifiant que les notes 4 et 5 produisent bien `"recommended"`. De même, `test_get_book_status_recommended` échouerait via l'endpoint HTTP. Ces deux niveaux de test (unitaire direct + via HTTP) assurent une détection fiable de toute régression sur la logique de statut.

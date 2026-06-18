# tests/test_books.py – Tests unitaires et d'intégration de l'API livres

import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.services import compute_status
from src.models import Book


# ---------------------------------------------------------------------------
# Données de test réutilisables
# ---------------------------------------------------------------------------

BOOK_PAYLOAD = {
    "title": "Clean Code",
    "author": "Robert C. Martin",
    "year": 2008,
    "rating": 5,
}


# ---------------------------------------------------------------------------
# Tests – Routes HTTP
# ---------------------------------------------------------------------------

def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API Books OK"}


def test_create_book_retourne_201(client):
    response = client.post("/books", json=BOOK_PAYLOAD)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Clean Code"
    assert data["author"] == "Robert C. Martin"
    assert "id" in data


def test_create_book_validation_title_trop_court(client):
    """Le titre doit comporter au moins 2 caractères."""
    payload = {**BOOK_PAYLOAD, "title": "A"}
    response = client.post("/books", json=payload)
    assert response.status_code == 422  # Unprocessable Entity


def test_create_book_validation_year_trop_ancien(client):
    """L'année doit être >= 1900."""
    payload = {**BOOK_PAYLOAD, "year": 1899}
    response = client.post("/books", json=payload)
    assert response.status_code == 422


def test_create_book_validation_rating_hors_bornes(client):
    """La note doit être entre 0 et 5."""
    payload = {**BOOK_PAYLOAD, "rating": 6}
    response = client.post("/books", json=payload)
    assert response.status_code == 422


def test_list_books_vide(client):
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json() == []


def test_list_books_apres_creation(client):
    client.post("/books", json=BOOK_PAYLOAD)
    response = client.get("/books")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_book_existant(client):
    created = client.post("/books", json=BOOK_PAYLOAD).json()
    response = client.get(f"/books/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Clean Code"


def test_get_book_inexistant_retourne_404(client):
    response = client.get("/books/999")
    assert response.status_code == 404


def test_update_book(client):
    created = client.post("/books", json=BOOK_PAYLOAD).json()
    updated_payload = {**BOOK_PAYLOAD, "title": "Clean Code (2nd Edition)", "rating": 4}
    response = client.put(f"/books/{created['id']}", json=updated_payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Clean Code (2nd Edition)"


def test_update_book_inexistant_retourne_404(client):
    response = client.put("/books/999", json=BOOK_PAYLOAD)
    assert response.status_code == 404


def test_delete_book(client):
    created = client.post("/books", json=BOOK_PAYLOAD).json()
    response = client.delete(f"/books/{created['id']}")
    assert response.status_code == 204
    # Vérification que le livre n'existe plus
    assert client.get(f"/books/{created['id']}").status_code == 404


def test_delete_book_inexistant_retourne_404(client):
    response = client.delete("/books/999")
    assert response.status_code == 404


def test_get_book_status_recommended(client):
    created = client.post("/books", json={**BOOK_PAYLOAD, "rating": 5}).json()
    response = client.get(f"/books/{created['id']}/status")
    assert response.status_code == 200
    assert response.json()["status"] == "recommended"


def test_get_book_status_inexistant_retourne_404(client):
    response = client.get("/books/999/status")
    assert response.status_code == 404


# ---------------------------------------------------------------------------
# Tests – compute_status (logique métier pure, sans HTTP)
# ---------------------------------------------------------------------------

def _make_book(rating: int) -> Book:
    """Crée un objet Book factice pour tester compute_status sans base."""
    book = Book()
    book.id = 1
    book.title = "Test"
    book.author = "Auteur"
    book.year = 2000
    book.rating = rating
    return book


def test_compute_status_recommended():
    assert compute_status(_make_book(5)) == "recommended"
    assert compute_status(_make_book(4)) == "recommended"


def test_compute_status_average():
    assert compute_status(_make_book(3)) == "average"
    assert compute_status(_make_book(2)) == "average"


def test_compute_status_bad():
    assert compute_status(_make_book(1)) == "bad"
    assert compute_status(_make_book(0)) == "bad"


# ---------------------------------------------------------------------------
# Marqueur pytest – Test ignoré volontairement
# ---------------------------------------------------------------------------

@pytest.mark.skipif(
    condition=True,
    reason="Test de pagination non implémenté : la route GET /books ne supporte pas encore les paramètres limit/offset",
)
def test_pagination_books(client):
    """
    Ce test documente une fonctionnalité à venir : la pagination de la liste
    des livres via les paramètres query `limit` et `offset`.
    Il est ignoré tant que la fonctionnalité n'est pas développée.
    """
    for i in range(10):
        client.post("/books", json={**BOOK_PAYLOAD, "title": f"Livre {i}"})
    response = client.get("/books?limit=5&offset=0")
    assert response.status_code == 200
    assert len(response.json()) == 5

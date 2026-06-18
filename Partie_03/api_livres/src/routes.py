# routes.py – Déclaration des routes de l'API livres

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .database import get_db
from .schemas import BookCreate, BookResponse, BookStatus
from . import services

router = APIRouter()


@router.get("/", summary="Health check")
def root():
    """Point d'entrée simple pour vérifier que l'API est opérationnelle."""
    return {"message": "API Books OK"}


@router.post(
    "/books",
    response_model=BookResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Créer un livre",
)
def create_book(payload: BookCreate, db: Session = Depends(get_db)):
    """Ajoute un nouveau livre en base et retourne le livre créé (code 201)."""
    return services.create_book(db, payload)


@router.get("/books", response_model=list[BookResponse], summary="Lister les livres")
def list_books(db: Session = Depends(get_db)):
    """Retourne la liste complète des livres."""
    return services.get_all_books(db)


@router.get("/books/{book_id}", response_model=BookResponse, summary="Obtenir un livre")
def get_book(book_id: int, db: Session = Depends(get_db)):
    """Retourne un livre par son identifiant. Erreur 404 si introuvable."""
    book = services.get_book_by_id(db, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Livre avec l'id {book_id} introuvable.",
        )
    return book


@router.put("/books/{book_id}", response_model=BookResponse, summary="Modifier un livre")
def update_book(book_id: int, payload: BookCreate, db: Session = Depends(get_db)):
    """Met à jour un livre existant. Erreur 404 si introuvable."""
    book = services.update_book(db, book_id, payload)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Livre avec l'id {book_id} introuvable.",
        )
    return book


@router.delete(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Supprimer un livre",
)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    """Supprime un livre. Erreur 404 si introuvable. Code 204 si succès."""
    deleted = services.delete_book(db, book_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Livre avec l'id {book_id} introuvable.",
        )


@router.get(
    "/books/{book_id}/status",
    response_model=BookStatus,
    summary="Statut d'un livre",
)
def get_book_status(book_id: int, db: Session = Depends(get_db)):
    """Retourne le statut éditorial calculé ('recommended', 'average' ou 'bad')."""
    book = services.get_book_by_id(db, book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Livre avec l'id {book_id} introuvable.",
        )
    return BookStatus(id=book.id, status=services.compute_status(book))


# ---------------------------------------------------------------------------
# Routes bonus
# ---------------------------------------------------------------------------

@router.get(
    "/books/top",
    response_model=list[BookResponse],
    summary="[BONUS] Livres recommandés",
)
def get_top_books(db: Session = Depends(get_db)):
    """Retourne les livres avec une note >= 4 (livres recommandés)."""
    from .models import Book
    return db.query(Book).filter(Book.rating >= 4).all()


@router.get(
    "/books/search",
    response_model=list[BookResponse],
    summary="[BONUS] Recherche par auteur",
)
def search_by_author(author: str, db: Session = Depends(get_db)):
    """Recherche les livres dont l'auteur contient le terme donné (insensible à la casse)."""
    from .models import Book
    return db.query(Book).filter(Book.author.ilike(f"%{author}%")).all()

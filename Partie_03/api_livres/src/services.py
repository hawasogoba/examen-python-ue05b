# services.py – Logique métier et accès à la base de données
# Aucune dépendance FastAPI ici : ces fonctions peuvent être testées isolément.

from sqlalchemy.orm import Session

from .models import Book
from .schemas import BookCreate


def create_book(db: Session, payload: BookCreate) -> Book:
    """Crée un nouveau livre en base et retourne l'objet persisté."""
    book = Book(**payload.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)  # récupère l'id généré par la base
    return book


def get_all_books(db: Session) -> list[Book]:
    """Retourne tous les livres de la base."""
    return db.query(Book).all()


def get_book_by_id(db: Session, book_id: int) -> Book | None:
    """Retourne le livre correspondant à l'id, ou None s'il n'existe pas."""
    return db.query(Book).filter(Book.id == book_id).first()


def update_book(db: Session, book_id: int, payload: BookCreate) -> Book | None:
    """
    Met à jour un livre existant avec les nouvelles données.
    Retourne le livre mis à jour, ou None si l'id est introuvable.
    """
    book = get_book_by_id(db, book_id)
    if book is None:
        return None
    for field, value in payload.model_dump().items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


def delete_book(db: Session, book_id: int) -> bool:
    """
    Supprime le livre correspondant à l'id.
    Retourne True si supprimé, False si introuvable.
    """
    book = get_book_by_id(db, book_id)
    if book is None:
        return False
    db.delete(book)
    db.commit()
    return True


def compute_status(book: Book) -> str:
    """
    Calcule le statut éditorial d'un livre selon sa note.
    Règle métier :
      rating >= 4  → "recommended"
      rating >= 2  → "average"
      rating < 2   → "bad"
    """
    if book.rating >= 4:
        return "recommended"
    if book.rating >= 2:
        return "average"
    return "bad"

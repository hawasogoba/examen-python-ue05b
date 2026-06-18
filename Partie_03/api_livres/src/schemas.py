# schemas.py – Schémas Pydantic (validation des données entrantes/sortantes)

from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    """
    Données envoyées par le client lors d'un POST ou PUT.
    Toutes les contraintes métier sont déclarées ici : Pydantic les valide
    automatiquement avant même que le code de route soit exécuté.
    """

    title: str = Field(..., min_length=2, description="Titre du livre (min 2 caractères)")
    author: str = Field(..., min_length=2, description="Auteur (min 2 caractères)")
    year: int = Field(..., ge=1900, description="Année de publication (>= 1900)")
    rating: int = Field(..., ge=0, le=5, description="Note entre 0 et 5")


class BookResponse(BaseModel):
    """
    Données renvoyées par l'API au client.
    `from_attributes=True` permet à Pydantic de lire les attributs
    d'un objet SQLAlchemy directement (au lieu d'un dict).
    """

    id: int
    title: str
    author: str
    year: int
    rating: int

    model_config = {"from_attributes": True}


class BookStatus(BaseModel):
    """Réponse de l'endpoint GET /books/{id}/status."""

    id: int
    status: str

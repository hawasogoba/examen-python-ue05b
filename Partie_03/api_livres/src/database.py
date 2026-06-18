# database.py – Configuration de la connexion SQLAlchemy + SQLite

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite stocké dans un fichier local ; en mémoire pour les tests via override
DATABASE_URL = "sqlite:///./books.db"

# check_same_thread=False : requis pour SQLite avec FastAPI (requêtes multi-threads)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Classe de base dont héritent tous les modèles SQLAlchemy."""
    pass


def get_db():
    """
    Générateur de session SQLAlchemy utilisé comme dépendance FastAPI.
    Garantit la fermeture de la session même en cas d'exception.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

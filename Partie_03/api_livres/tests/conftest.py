# conftest.py – Configuration globale des tests

import sys
import os
import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database import Base, get_db
from src.main import app

# SQLite :memory: avec une seule connexion partagée entre le setup et les sessions de test.
# Sans cela, chaque connexion à sqlite:///memory: voit une base différente et vide.
TEST_DATABASE_URL = "sqlite:///:memory:"
engine_test = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# Connexion persistante unique réutilisée par toutes les sessions de test
connection = engine_test.connect()
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=connection)


def override_get_db():
    """Remplace get_db pour utiliser la connexion partagée en mémoire."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def reset_db():
    """Recrée les tables avant chaque test via la connexion partagée."""
    Base.metadata.drop_all(bind=connection)
    Base.metadata.create_all(bind=connection)
    yield
    Base.metadata.drop_all(bind=connection)


@pytest.fixture
def client():
    return TestClient(app)

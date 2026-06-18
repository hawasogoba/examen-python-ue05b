# main.py – Point d'entrée de l'application FastAPI

from contextlib import asynccontextmanager
from fastapi import FastAPI

from .database import Base, engine
from .routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Crée les tables au démarrage de l'application.
    Utiliser le lifespan (plutôt qu'un create_all() au niveau module)
    évite un effet de bord lors de l'import dans les tests : sans cela,
    les tables seraient créées dans la base de production même quand
    les tests utilisent une base en mémoire via dependency_overrides.
    """
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    lifespan=lifespan,
    title="API Livres",
    description="API REST de gestion de livres – MBA Big Data & IA, UE05.B",
    version="1.0.0",
)

# Inclusion du router principal (toutes les routes sont dans routes.py)
app.include_router(router)

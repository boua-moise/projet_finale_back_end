from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import auth_router
from app.api.groupe import groupe_router
from app.api.taches import taches_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # domaines autorisés
    allow_credentials=True,
    allow_methods=["*"],            # toutes les méthodes (GET, POST, PUT, DELETE)
    allow_headers=["*"],            # tous les headers (Authorization, Content-Type, etc.)
)

app.include_router(auth_router)
app.include_router(groupe_router)
app.include_router(taches_router)

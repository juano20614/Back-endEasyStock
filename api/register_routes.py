from fastapi import APIRouter
from core.views import registro_view

def register_routes(app):
    print("👉 Registrando rutas del módulo de registro...")
    app.include_router(registro_view.router)

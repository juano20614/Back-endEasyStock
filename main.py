from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.register_routes import register_routes
from fastapi import FastAPI
from core.views import registro_view, login_view

# 1️⃣ Crear la aplicación FastAPI
app = FastAPI(title="BackEasyStock API")

# 2️⃣ Configurar CORS (para permitir peticiones desde el frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # o pon aquí la URL de tu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3️⃣ Registrar tus rutas
register_routes(app)

# 4️⃣ Ruta de prueba
@app.get("/")
def home():
    return {"message": "Servidor FastAPI funcionando correctamente 🚀"}

app.include_router(registro_view.router)
app.include_router(login_view.router)
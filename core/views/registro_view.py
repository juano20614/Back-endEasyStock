from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from core.services.registro_service import RegistroService
from core.repositories.user_repository import RegistroRepository
from core.db.dbconnection import get_db_connection





router = APIRouter()
class RegistroRequest(BaseModel):
    nombre: str
    correo: str
    telefono: str
    direccion: str
    contrasena: str
    confirmar: str
    tipo: Optional[str] = None

@router.post("/registro")

def registrar_usuario(data: dict, conn=Depends(get_db_connection)):
    print("📩 Datos recibidos:", data)  
    repo = RegistroRepository(conn)
    service = RegistroService(repo)
    
  
    try:
        usuario = service.registrar_usuario(
            data.get("nombre"),
            data.get("correo"),
            data.get("telefono"),
            data.get("direccion"),
            data.get("tipo"),
            data.get("contrasena"),
            data.get("confirmar")
        )
        return {"message": "Usuario registrado correctamente", "usuario": usuario.__dict__}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
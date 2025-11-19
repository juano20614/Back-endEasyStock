from fastapi import APIRouter, Depends
from pydantic import BaseModel
from core.db.dbconnection import get_db_connection
from core.repositories.user_repository import UserRepository
from core.services.login_service import LoginService

router = APIRouter()

class LoginRequest(BaseModel):
    correo: str
    contrasena: str

@router.post("/login")
def login(request: LoginRequest, conn=Depends(get_db_connection)):
    repo = UserRepository(conn)
    service = LoginService(repo)
    resultado = service.autenticar(request.correo, request.contrasena)
    return resultado

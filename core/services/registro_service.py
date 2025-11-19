# core/services/registro_service.py
from core.repositories.user_repository import RegistroRepository

from fastapi import HTTPException

import bcrypt

class RegistroService:
    def __init__(self, repo: RegistroRepository):
        self.repo = repo

    def registrar_usuario(self, nombre, correo, telefono, direccion, tipo, contrasena, confirmar):
        if not nombre or not correo or not contrasena:
            raise HTTPException(status_code=400, detail="El nombre, correo y contraseña son obligatorios")

        if contrasena != confirmar:
            raise HTTPException(status_code=400, detail="Las contraseñas no coinciden")

        # 🔒 Encriptar la contraseña
        hashed_password = bcrypt.hashpw(contrasena.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        # Guardar con la contraseña encriptada
        return self.repo.crear_registro(nombre, correo, telefono, direccion, tipo, hashed_password)

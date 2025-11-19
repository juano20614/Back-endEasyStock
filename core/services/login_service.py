import bcrypt
from core.utils.jwt_handler import crear_token

class LoginService:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def autenticar(self, correo: str, contrasena: str):
        user = self.user_repository.get_by_email(correo)
        if not user:
            return {"success": False, "msg": "Usuario no encontrado"}

        contrasena_hash = user["contrasena"].encode("utf-8")
        if not bcrypt.checkpw(contrasena.encode("utf-8"), contrasena_hash):
            return {"success": False, "msg": "Contraseña incorrecta"}

        # Generar el token con la info básica del usuario
        token_data = {"correo": user["correo"], "id": user["id"]}
        token = crear_token(token_data)

        return {
            "success": True,
            "usuario": {
                "id": user["id"],
                "nombre": user["nombre"],
                "correo": user["correo"],
            },
            "token": token
        }

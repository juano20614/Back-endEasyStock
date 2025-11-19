from psycopg2.extras import RealDictCursor
from core.models.registro_model import Registro


class RegistroRepository:
    def __init__(self, conn):
        self.conn = conn

    def crear_registro(self, nombre, correo, telefono, direccion, tipo, contrasena):
        query = """
        INSERT INTO registro (nombre, correo, telefono, direccion, tipo, contrasena)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id, nombre, correo, telefono, direccion, tipo, fecha_registro
        """
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(query, (nombre, correo, telefono, direccion, tipo, contrasena))
            nuevo = cur.fetchone()
            self.conn.commit()
            return Registro(**nuevo)
        

class UserRepository:
    def __init__(self, conn):
        self.conn = conn

    def get_by_email(self, correo: str):
        with self.conn.cursor() as cur:
            cur.execute("SELECT * FROM registro WHERE correo = %s", (correo,))
            return cur.fetchone()

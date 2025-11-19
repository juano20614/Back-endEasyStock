from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Registro:
    id: int
    nombre: str
    correo: str
    telefono: str
    direccion: str
    tipo: Optional[str] = None
    contrasena: str = None
    fecha_registro: Optional[datetime] = None

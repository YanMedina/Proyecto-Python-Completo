# Representa un rol del sistema.

# Clase pura de dominio que representa un Rol del sistema
class Rol:
    """Clase pura de dominio que representa un Rol del sistema."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, id_rol: int=None, nombre_rol: str='', descripcion: str='', estado: str='Activo'):
        self.id_rol = id_rol
        self.nombre_rol = nombre_rol
        self.descripcion = descripcion
        self.estado = estado

    # Devuelve una representación legible del objeto.
    def __repr__(self) -> str:
        return f"<Rol id={self.id_rol} nombre='{self.nombre_rol}'>"

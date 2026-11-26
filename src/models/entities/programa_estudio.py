# Representa un programa de estudio.

# Clase pura de dominio que representa a un Programa de Estudio (Carrera)
class ProgramaEstudio:
    """Clase pura de dominio que representa a un Programa de Estudio (Carrera)."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, id_programa: int=None, codigo_programa: str='', nombre_programa: str='', estado: str='Activo', creado_en=None):
        self.id_programa = id_programa
        self.codigo_programa = codigo_programa
        self.nombre_programa = nombre_programa
        self.estado = estado
        self.creado_en = creado_en

    # Gestiona la operación es activo.
    @property
    def es_activo(self) -> bool:
        return self.estado == 'Activo'

    # Devuelve una representación legible del objeto.
    def __repr__(self) -> str:
        return f"<ProgramaEstudio id={self.id_programa} codigo='{self.codigo_programa}'>"

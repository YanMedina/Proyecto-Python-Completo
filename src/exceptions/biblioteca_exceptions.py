# Define las excepciones utilizadas para informar errores de la aplicación.

# Excepción base para los errores de la aplicación de biblioteca
class BibliotecaException(Exception):
    """Excepción base para los errores de la aplicación de biblioteca."""
    pass

# Se dispara cuando el correo o contraseña son incorrectos
class CredencialesInvalidasError(BibliotecaException):
    """Se dispara cuando el correo o contraseña son incorrectos."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, mensaje: str='Correo o contraseña de acceso incorrectos.'):
        super().__init__(mensaje)

# Se dispara cuando una cuenta de usuario ha sido desactivada
class UsuarioInactivoError(BibliotecaException):
    """Se dispara cuando una cuenta de usuario ha sido desactivada."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, mensaje: str='Su cuenta se encuentra inhabilitada en el sistema.'):
        super().__init__(mensaje)

# Se dispara cuando los datos ingresados no cumplen el formato o rango requerido
class ValidacionDatosError(BibliotecaException):
    """Se dispara cuando los datos ingresados no cumplen el formato o rango requerido."""
    pass

# Se dispara cuando se intenta registrar un ISBN que ya existe en la BD
class LibroYaExisteError(BibliotecaException):
    """Se dispara cuando se intenta registrar un ISBN que ya existe en la BD."""
    pass

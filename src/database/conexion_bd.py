# Centraliza la configuración y apertura de conexiones a MySQL.

import mysql.connector
from mysql.connector import Error

# Clase helper especializada en gestionar las conexiones a MySQL
class ConexionBD:
    """Clase helper especializada en gestionar las conexiones a MySQL."""
    _CONFIG = {
        'host': 'localhost',
        'user': 'root',

        # Credenciales configuradas para esta instalación de MySQL.
        'password': 'Medina2004',

        # Base de datos definida por los scripts SQL del proyecto.
        'database': 'bd_libros',

        # Puerto configurado para el servidor MySQL local.
        'port': 3306,
        'charset': 'utf8mb4',
        'use_unicode': True,
    }

    # Abre y devuelve una nueva conexión a la base de datos
    @staticmethod
    def obtener_conexion():
        """Abre y devuelve una nueva conexión a la base de datos."""
        try:
            conexion = mysql.connector.connect(**ConexionBD._CONFIG)
            return conexion
        except Error as err:
            raise Exception(f'Error crítico de conexión a la Base de Datos: {err}')

    # Ejecuta un Stored Procedure que devuelve un conjunto de resultados (SELECT)
    @staticmethod
    def ejecutar_sp_resultado(nombre_sp: str, parametros: list=None) -> list[dict]:
        """

        Ejecuta un Stored Procedure que devuelve un conjunto de resultados (SELECT).

        Garantiza el cierre seguro de cursores y conexiones en el bloque finally.

        """
        conexion = None
        cursor = None
        resultados = []
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc(nombre_sp, parametros or [])
            for result in cursor.stored_results():
                resultados = result.fetchall()
            conexion.commit()
            return resultados
        except Error as err:
            if conexion and conexion.is_connected():
                conexion.rollback()
            raise Exception(f'Fallo en la ejecución del procedimiento almacenado [{nombre_sp}]: {err}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

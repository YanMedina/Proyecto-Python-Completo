"""Acceso a datos de empleados mediante los procedimientos almacenados de MySQL."""

from typing import List, Dict, Any, Optional
from database.conexion_bd import ConexionBD
from models.entities.empleado import Empleado
from exceptions.biblioteca_exceptions import BibliotecaException

class EmpleadoModel:
    """DAO de empleados: concentra consultas y cambios de la entidad en la BD."""

    # Registra un empleado y devuelve el identificador que entrega el procedimiento.
    @staticmethod
    def registrar(empleado: Empleado) -> int:
        """Guarda un empleado; revierte la transacción y traduce errores a BibliotecaException."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (empleado.numero_documento, empleado.nombres, empleado.apellidos, empleado.nombre_usuario, empleado.clave_hash, empleado.rol_id, empleado.codigo_empleado, empleado.cargo, empleado.turno, 0)
            resultado = cursor.callproc('sp_empleado_registrar', parametros)
            conexion.commit()
            return resultado[9]
        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()
            raise BibliotecaException(f'Error transaccional al registrar empleado: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Busca un empleado por el ID de usuario y devuelve una fila como diccionario.
    @staticmethod
    def obtener_por_id(id_usuario: int) -> Optional[Dict[str, Any]]:
        """Retorna los datos del empleado o None si el procedimiento no encuentra filas."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_empleado_obtener_por_id', (id_usuario,))
            for resultado in cursor.stored_results():
                return resultado.fetchone()
            return None
        except Exception as error:
            raise BibliotecaException(f'Error al consultar colaborador por ID: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Actualiza los campos del empleado dentro de una transacción.
    @staticmethod
    def actualizar(empleado: Empleado) -> bool:
        """Actualiza un empleado y confirma los cambios si la operación termina bien."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            parametros = (empleado.id_usuario, empleado.numero_documento, empleado.nombres, empleado.apellidos, empleado.nombre_usuario, empleado.clave_hash, empleado.rol_id, empleado.codigo_empleado, empleado.cargo, empleado.turno)
            cursor.callproc('sp_empleado_actualizar', parametros)
            conexion.commit()
            return True
        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()
            raise BibliotecaException(f'Falla transaccional al actualizar: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Lista empleados aplicando el criterio recibido; criterio vacío permite listar todos.
    @staticmethod
    def listar(criterio: str='') -> List[Dict[str, Any]]:
        """Devuelve las filas encontradas como una lista de diccionarios."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_empleados_listar', (criterio,))
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BibliotecaException(f'Error al listar empleados: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Elimina de forma lógica por defecto; la eliminación física es opcional.
    @staticmethod
    def eliminar(id_usuario: int, logico: bool=True) -> bool:
        """Elimina un empleado y explica el conflicto si existen registros relacionados."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor()
            if logico:
                cursor.callproc('sp_empleado_eliminar_logico', (id_usuario,))
            else:
                cursor.callproc('sp_empleado_eliminar_fisico', (id_usuario,))
            conexion.commit()
            return True
        except Exception as error:
            if conexion and conexion.is_connected():
                conexion.rollback()
            if '1451' in str(error) or 'foreign key' in str(error).lower():
                raise BibliotecaException('Integridad Referencial: No se puede eliminar físicamente porque el empleado tiene operaciones históricas vinculadas. Utilice la baja lógica.')
            raise BibliotecaException(f'Error al eliminar colaborador: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Consulta los empleados según los filtros recibidos.
    @staticmethod
    def filtrar_multinivel(rol_id: int, turno: str, solo_activos: int, criterio: str) -> list:
        """Filtra por rol, turno, estado y texto libre, devolviendo las filas encontradas."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            parametros = (rol_id, turno, solo_activos, criterio)
            cursor.callproc('sp_empleados_filtrar_multinivel', parametros)
            for resultado in cursor.stored_results():
                return resultado.fetchall()
            return []
        except Exception as error:
            raise BibliotecaException(f'Error en filtro multinivel: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    # Consulta los seis indicadores del tablero según los filtros seleccionados.
    @staticmethod
    def obtener_estadisticas_dashboard(rol_id: int, turno: str, solo_activos: int) -> dict:
        """Ejecuta el SP de agregación y retorna los seis indicadores del tablero."""
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            # El cursor de diccionario devuelve cada fila como {columna: valor}.
            cursor = conexion.cursor(dictionary=True)
            parametros = (rol_id, turno, solo_activos)
            cursor.callproc('sp_dashboard_estadisticas_personal', parametros)
            for resultado in cursor.stored_results():
                fila = resultado.fetchone()
                return fila if fila else {}
            return {}
        except Exception as error:
            raise BibliotecaException(f"Error en DAO al consultar estadísticas: {error}")
        finally:
            # Cierra siempre cursor y conexión, incluso si ocurre un error.
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

# Muestra un resumen estadístico del personal.

from PySide6.QtWidgets import QGridLayout, QLabel, QMessageBox, QVBoxLayout, QWidget
from database.conexion_bd import ConexionBD

# Resumen general del personal, calculado por el procedimiento de MySQL
class DashboardView(QWidget):
    """Resumen general del personal, calculado por el procedimiento de MySQL."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Tablero Estadístico')
        self.resize(620, 300)
        layout = QVBoxLayout(self)
        title = QLabel('Resumen del personal')
        title.setStyleSheet('font-size: 20px; font-weight: bold; padding: 8px')
        layout.addWidget(title)
        grid = QGridLayout()
        self._valores = {}
        for index, (key, caption) in enumerate((('total_personal', 'Total de personal'), ('total_activos', 'Activos'), ('total_inactivos', 'Inactivos'), ('turno_manana', 'Turno mañana'), ('turno_tarde', 'Turno tarde'), ('turno_noche', 'Turno noche'))):
            label = QLabel('—')
            label.setStyleSheet('font-size: 24px; font-weight: bold')
            grid.addWidget(QLabel(caption), index // 3 * 2, index % 3)
            grid.addWidget(label, index // 3 * 2 + 1, index % 3)
            self._valores[key] = label
        layout.addLayout(grid)
        self._cargar_datos()

    # Carga la información necesaria para esta vista.
    def _cargar_datos(self):
        conexion = None
        cursor = None
        try:
            conexion = ConexionBD.obtener_conexion()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc('sp_dashboard_estadisticas_personal', (0, 'TODOS', 0))
            for resultado in cursor.stored_results():
                datos = resultado.fetchone() or {}
                for clave, etiqueta in self._valores.items():
                    etiqueta.setText(str(datos.get(clave, 0)))
                break
        except Exception as error:
            QMessageBox.critical(self, 'Error', f'No se pudieron cargar las estadísticas: {error}')
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

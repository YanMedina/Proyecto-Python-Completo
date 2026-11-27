# Presenta el tablero gerencial y conecta los filtros con las estadísticas de empleados.

from PySide6.QtCharts import (
    QBarCategoryAxis,
    QBarSeries,
    QBarSet,
    QChart,
    QChartView,
    QPieSeries,
    QValueAxis,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QLabel, QMessageBox, QVBoxLayout, QWidget
from controllers.empleado_controller import EmpleadoController
from controllers.rol_controller import RolController
from exceptions.biblioteca_exceptions import BibliotecaException
from views.empleado_form_dialog import EmpleadoFormDialog
from views.ui.frm_dashboard_ui import Ui_DashboardForm


# Vista del tablero: hereda los controles generados por Qt Designer.
class DashboardView(QWidget, Ui_DashboardForm):
    """Muestra KPIs, gráficos dinámicos y el registro transaccional de personal."""

    # Inicializa el formulario, los controladores, los filtros y las vistas de gráficos.
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.setWindowTitle('Tablero Gerencial de Personal')
        self._controlador_emp = EmpleadoController()
        self._controlador_rol = RolController()
        self._vista_pastel = self._crear_visor_grafico(
            self.frame_grafico_estado, 'Disponibilidad del Personal (%)'
        )
        self._vista_barras = self._crear_visor_grafico(
            self.frame_grafico_turnos, 'Distribución de Personal por Turno'
        )
        self._cargar_combo_roles()
        self.cbo_rol.currentIndexChanged.connect(self._actualizar_tablero)
        self.cbo_turno.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_activos.toggled.connect(self._actualizar_tablero)
        self.btn_nuevo_tx.clicked.connect(self._abrir_registro_transaccional)
        self._actualizar_tablero()

    # Crea el rótulo y el visor QtCharts dentro del QFrame indicado.
    def _crear_visor_grafico(self, contenedor_frame, titulo) -> QChartView:
        """Prepara el contenedor con su encabezado visible y un gráfico vacío."""
        contenedor_frame.setStyleSheet(
            'QFrame { border: 1px solid #c8c8c8; border-radius: 4px; }'
        )
        layout = QVBoxLayout(contenedor_frame)
        layout.setContentsMargins(8, 6, 8, 8)
        etiqueta = QLabel(titulo, contenedor_frame)
        etiqueta.setStyleSheet('border: 0; font-weight: 500;')
        layout.addWidget(etiqueta)
        visor = QChartView(contenedor_frame)
        visor.setRenderHint(QPainter.RenderHint.Antialiasing)
        layout.addWidget(visor, 1)
        return visor

    # Carga roles disponibles sin disparar consultas durante la inicialización.
    def _cargar_combo_roles(self):
        """Llena el combo con todos los roles y los roles activos del sistema."""
        try:
            self.cbo_rol.blockSignals(True)
            rol_previo = self.cbo_rol.currentData()
            self.cbo_rol.clear()
            self.cbo_rol.addItem('-- Todos los Roles --', 0)
            for rol in self._controlador_rol.obtener_roles():
                self.cbo_rol.addItem(rol.nombre_rol, rol.id_rol)
            if rol_previo is not None:
                indice = self.cbo_rol.findData(rol_previo)
                if indice >= 0:
                    self.cbo_rol.setCurrentIndex(indice)
        except BibliotecaException as error:
            QMessageBox.critical(
                self, 'Error de Sincronización', f'No se pudo cargar roles: {error}'
            )
        finally:
            self.cbo_rol.blockSignals(False)

    # Consulta al controlador y actualiza las tarjetas y gráficos del tablero.
    def _actualizar_tablero(self, *_args):
        """Pasa los filtros actuales al controlador y dibuja los resultados."""
        try:
            rol_id = int(self.cbo_rol.currentData() or 0)
            datos = self._controlador_emp.obtener_estadisticas_dashboard(
                rol_id,
                self.cbo_turno.currentText(),
                self.chk_activos.isChecked(),
            ) or {}
            total = int(datos.get('total_personal', 0) or 0)
            activos = int(datos.get('total_activos', 0) or 0)
            inactivos = int(datos.get('total_inactivos', 0) or 0)
            manana = int(datos.get('turno_manana', 0) or 0)
            tarde = int(datos.get('turno_tarde', 0) or 0)
            noche = int(datos.get('turno_noche', 0) or 0)
            completo = int(datos.get('turno_completo', 0) or 0)
            self.lbl_kpi_total.setText(str(total))
            self.lbl_kpi_activos.setText(str(activos))
            self.lbl_kpi_inactivos.setText(str(inactivos))
            self._dibujar_grafico_pastel(activos, inactivos, total)
            self._dibujar_grafico_barras(manana, tarde, noche, completo)
        except BibliotecaException as error:
            QMessageBox.critical(self, 'Error en Tablero', str(error))

    # Construye el gráfico circular con proporciones y rótulos por estado.
    def _dibujar_grafico_pastel(self, activos: int, inactivos: int, total: int):
        """Actualiza la vista de pastel con el total activo e inactivo."""
        serie = QPieSeries()
        divisor = total if total > 0 else 1
        for nombre, cantidad, color in (
            ('Activos', activos, '#2e7d32'),
            ('Inactivos', inactivos, '#9e9e9e'),
        ):
            if cantidad > 0:
                porcentaje = round(cantidad / divisor * 100, 1)
                porcion = serie.append(
                    f'{nombre}: {cantidad} ({porcentaje}%)', cantidad
                )
                porcion.setBrush(QColor(color))
                porcion.setLabelVisible(True)
        if total == 0:
            porcion_vacia = serie.append('Sin datos (0%)', 1)
            porcion_vacia.setBrush(QColor('#e0e0e0'))
            porcion_vacia.setLabelVisible(True)
        grafico = QChart()
        grafico.addSeries(serie)
        grafico.legend().hide()
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        self._vista_pastel.setChart(grafico)

    # Construye las tres columnas correspondientes a los turnos configurados.
    def _dibujar_grafico_barras(self, manana: int, tarde: int, noche: int, completo: int):
        """Actualiza el gráfico de barras con Mañana, Tarde y Noche."""
        conjunto = QBarSet('Colaboradores')
        conjunto.setColor(QColor('#3787b5'))
        conjunto.append([manana, tarde, noche, completo])
        serie = QBarSeries()
        serie.append(conjunto)
        grafico = QChart()
        grafico.addSeries(serie)
        grafico.legend().hide()
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        eje_x = QBarCategoryAxis()
        eje_x.append(['Mañana', 'Tarde', 'Noche', 'Completo'])
        grafico.addAxis(eje_x, Qt.AlignmentFlag.AlignBottom)
        serie.attachAxis(eje_x)
        eje_y = QValueAxis()
        eje_y.setLabelFormat('%d')
        eje_y.setRange(0, max(manana, tarde, noche, completo, 1) + 1)
        grafico.addAxis(eje_y, Qt.AlignmentFlag.AlignLeft)
        serie.attachAxis(eje_y)
        self._vista_barras.setChart(grafico)

    # Abre el formulario modal transaccional para registrar colaboradores.
    def _abrir_registro_transaccional(self):
        """Actualiza el tablero al cerrar correctamente el formulario de registro."""
        dialogo = EmpleadoFormDialog(parent=self)
        if dialogo.exec():
            self._actualizar_tablero()

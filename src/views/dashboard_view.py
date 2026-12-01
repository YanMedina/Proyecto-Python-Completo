# Muestra indicadores y gráficos del personal con filtros dinámicos.

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtCharts import QBarCategoryAxis, QBarSeries, QBarSet, QChart, QChartView, QPieSeries, QValueAxis
from PySide6.QtWidgets import QMessageBox, QVBoxLayout, QWidget

from controllers.empleado_controller import EmpleadoController
from controllers.rol_controller import RolController
from exceptions.biblioteca_exceptions import BibliotecaException
from views.empleado_form_dialog import EmpleadoFormDialog
from views.ui.frm_dashboard_ui import Ui_Form


class DashboardView(QWidget, Ui_Form):
    """Tablero gerencial con KPIs, gráficos y registro transaccional."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.setWindowTitle('Tablero Gerencial de Personal')
        self.resize(960, 580)
        self._controlador_emp = EmpleadoController()
        self._controlador_rol = RolController()
        self._vista_pastel = self._crear_visor_grafico(self.frame_grafico_estado)
        self._vista_barras = self._crear_visor_grafico(self.frame_grafico_turnos)
        self._cargar_combo_roles()
        self.cbo_rol.currentIndexChanged.connect(self._actualizar_tablero)
        self.cbo_turno.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_activos.stateChanged.connect(self._actualizar_tablero)
        self.btn_nuevo_tx.clicked.connect(self._abrir_registro_transaccional)
        self._actualizar_tablero()

    def _crear_visor_grafico(self, contenedor_frame):
        layout = contenedor_frame.layout()
        if layout is None:
            layout = QVBoxLayout(contenedor_frame)
            layout.setContentsMargins(4, 4, 4, 4)
        visor = QChartView(contenedor_frame)
        visor.setRenderHint(QPainter.RenderHint.Antialiasing)
        layout.addWidget(visor)
        return visor

    def _cargar_combo_roles(self):
        try:
            rol_previo = self.cbo_rol.currentData()
            roles = self._controlador_rol.obtener_roles()
            self.cbo_rol.blockSignals(True)
            self.cbo_rol.clear()
            self.cbo_rol.addItem('-- Todos los Roles --', 0)
            for rol in roles:
                self.cbo_rol.addItem(rol.nombre_rol, rol.id_rol)
            if rol_previo is not None:
                indice = self.cbo_rol.findData(rol_previo)
                if indice >= 0:
                    self.cbo_rol.setCurrentIndex(indice)
        except BibliotecaException as error:
            QMessageBox.critical(self, 'Error de Sincronización', f'No se pudieron cargar los roles: {error}')
        finally:
            self.cbo_rol.blockSignals(False)

    def _actualizar_tablero(self, *_args):
        try:
            rol_id = self.cbo_rol.currentData()
            if rol_id is None:
                rol_id = 0
            datos = self._controlador_emp.obtener_estadisticas_dashboard(
                int(rol_id), self.cbo_turno.currentText(), self.chk_activos.isChecked()
            )
            total = int(datos.get('total_personal') or 0)
            activos = int(datos.get('total_activos') or 0)
            inactivos = int(datos.get('total_inactivos') or 0)
            manana = int(datos.get('turno_manana') or 0)
            tarde = int(datos.get('turno_tarde') or 0)
            noche = int(datos.get('turno_noche') or 0)
            completo = int(datos.get('turno_completo') or 0)
            self.lbl_kpi_total.setText(str(total))
            self.lbl_kpi_activos.setText(str(activos))
            self.lbl_kpi_inactivos.setText(str(inactivos))
            self._dibujar_grafico_pastel(activos, inactivos, total)
            self._dibujar_grafico_barras(manana, tarde, noche, completo)
        except BibliotecaException as error:
            QMessageBox.critical(self, 'Error en Tablero', str(error))

    def _dibujar_grafico_pastel(self, activos: int, inactivos: int, total: int):
        serie = QPieSeries()
        divisor = total if total > 0 else 1
        if activos > 0:
            porcion = serie.append(f'Activos: {activos} ({round(activos / divisor * 100, 1)}%)', activos)
            porcion.setBrush(QColor('#2E7D32'))
            porcion.setLabelVisible(True)
        if inactivos > 0:
            porcion = serie.append(f'Inactivos: {inactivos} ({round(inactivos / divisor * 100, 1)}%)', inactivos)
            porcion.setBrush(QColor('#9E9E9E'))
            porcion.setLabelVisible(True)
        if total == 0:
            porcion = serie.append('Sin datos', 1)
            porcion.setBrush(QColor('#E0E0E0'))
            porcion.setLabelVisible(True)
        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle('Disponibilidad del Personal')
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_pastel.setChart(grafico)

    def _dibujar_grafico_barras(self, manana: int, tarde: int, noche: int, completo: int):
        conjunto = QBarSet('Colaboradores')
        conjunto.setColor(QColor('#1565C0'))
        conjunto.append([manana, tarde, noche, completo])
        serie = QBarSeries()
        serie.append(conjunto)
        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle('Distribución de Personal por Turno')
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
        grafico.legend().setVisible(False)
        self._vista_barras.setChart(grafico)

    def _abrir_registro_transaccional(self):
        dialogo = EmpleadoFormDialog(self)
        if dialogo.exec():
            self._cargar_combo_roles()
            self._actualizar_tablero()

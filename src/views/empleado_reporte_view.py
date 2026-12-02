# Muestra el reporte de empleados y sus filtros interactivos.

import csv
from pathlib import Path
from PySide6.QtCore import Qt, QTimer, QSize
from PySide6.QtGui import QBrush, QColor, QIcon
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QGroupBox, QHeaderView, QHBoxLayout, QLabel,
    QLineEdit, QMessageBox, QPushButton, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget, QFileDialog,
)
from controllers.empleado_controller import EmpleadoController
from controllers.rol_controller import RolController
from exceptions.biblioteca_exceptions import BibliotecaException

# Reporte de personal con filtros optimizados y ficha de selección
class EmpleadoReporteView(QWidget):
    """Reporte de personal con filtros optimizados y ficha de selección."""

    # Inicializa el objeto y prepara sus componentes.
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Consulta de Personal')
        self.resize(1120, 700)
        self._controlador_emp = EmpleadoController()
        self._controlador_rol = RolController()
        layout = QVBoxLayout(self)
        filtros = QHBoxLayout()
        filtros.addWidget(QLabel('Rol:'))
        self.cbo_rol = QComboBox()
        self.cbo_rol.setObjectName('cbo_rol')
        filtros.addWidget(self.cbo_rol)
        filtros.addWidget(QLabel('Turno:'))
        self.cbo_turno = QComboBox()
        self.cbo_turno.setObjectName('cbo_turno')
        self.cbo_turno.addItems(['TODOS', 'Mañana', 'Tarde', 'Noche'])
        filtros.addWidget(self.cbo_turno)
        self.chk_activos = QCheckBox('Mostrar solo personal activo')
        self.chk_activos.setObjectName('chk_activos')
        filtros.addWidget(self.chk_activos)
        self.txt_buscar = QLineEdit()
        self.txt_buscar.setObjectName('txt_buscar')
        self.txt_buscar.setPlaceholderText('Buscar por DNI o Apellidos...')
        self.txt_buscar.setClearButtonEnabled(True)
        filtros.addWidget(self.txt_buscar, 1)
        self.btn_limpiar = QPushButton('Limpiar Filtros')
        self.btn_limpiar.setObjectName('btn_limpiar')
        filtros.addWidget(self.btn_limpiar)
        layout.addLayout(filtros)
        self.tbl_reporte = QTableWidget(0, 7)
        self.tbl_reporte.setObjectName('tbl_reporte')
        self.tbl_reporte.setHorizontalHeaderLabels(['Código', 'DNI', 'Apellidos y Nombres', 'Cargo', 'Turno', 'Rol', 'Estado'])
        self.tbl_reporte.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tbl_reporte.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tbl_reporte.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.tbl_reporte.setAlternatingRowColors(True)
        header = self.tbl_reporte.horizontalHeader()
        for col in (0, 1, 3, 4, 5, 6):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.tbl_reporte)
        self.lbl_contador = QLabel('Mostrando 0 registros')
        self.lbl_contador.setObjectName('lbl_contador')
        layout.addWidget(self.lbl_contador)
        grupo_detalle = QGroupBox('Ficha Rápida del Colaborador Seleccionado')
        detalle_layout = QVBoxLayout(grupo_detalle)
        self.lbl_detalle_empleado = QLabel('Seleccione un registro de la tabla para ver su cuenta de acceso y detalles...')
        self.lbl_detalle_empleado.setObjectName('lbl_detalle_empleado')
        self.lbl_detalle_empleado.setWordWrap(True)
        detalle_layout.addWidget(self.lbl_detalle_empleado)
        layout.addWidget(grupo_detalle)
        self._timer_busqueda = QTimer(self)
        self._timer_busqueda.setSingleShot(True)
        self._timer_busqueda.timeout.connect(self._aplicar_filtros)
        self._cargar_combo_roles()
        self.cbo_rol.currentIndexChanged.connect(self._aplicar_filtros)
        self.cbo_turno.currentIndexChanged.connect(self._aplicar_filtros)
        self.chk_activos.stateChanged.connect(self._aplicar_filtros)
        self.txt_buscar.textChanged.connect(self._al_escribir_busqueda)
        self.btn_limpiar.clicked.connect(self._limpiar_todos_los_filtros)
        # Botón de exportación: usa el icono local para funcionar en distintos equipos.
        self.btn_imprimir = QPushButton()
        self.btn_imprimir.setObjectName('btn_imprimir')
        self.btn_imprimir.setFixedSize(42, 36)
        # Carga recursos gráficos locales para impresión y exportación.
        ruta_iconos = Path(__file__).resolve().parent.parent / 'assets' / 'icons'
        # El botón con el logo de Excel es el que ejecuta la exportación.
        self.btn_excel = QPushButton()
        self.btn_excel.setObjectName('btn_excel')
        self.btn_excel.setFixedSize(42, 36)
        self.btn_excel.setIcon(QIcon(str(ruta_iconos / 'excel.png')))
        self.btn_excel.setIconSize(QSize(30, 30))
        self.btn_excel.setToolTip('Exportar reporte a Excel (CSV)')
        self.btn_imprimir.setText('')
        self.btn_imprimir.setToolTip('')
        self.btn_imprimir.setEnabled(False)
        self.btn_imprimir.setStyleSheet('''
            QPushButton { background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; }
            QPushButton:hover { background-color: #dcfce7; border: 1px solid #16a34a; }
        ''')
        barra_inferior = QHBoxLayout()
        barra_inferior.addWidget(self.lbl_contador)
        barra_inferior.addStretch()
        barra_inferior.addWidget(self.btn_imprimir)
        barra_inferior.addWidget(self.btn_excel)
        layout.insertLayout(2, barra_inferior)
        self.btn_excel.clicked.connect(self._exportar_a_excel)
        self.tbl_reporte.itemSelectionChanged.connect(self._al_seleccionar_fila)
        self._aplicar_filtros()

    def _exportar_excel(self):
        """Guarda en CSV las cabeceras y filas visibles de la tabla para Excel."""
        # Evita crear un archivo vacío cuando la tabla no tiene resultados.
        if self.tbl_reporte.rowCount() == 0:
            QMessageBox.information(self, 'Sin datos', 'No hay filas visibles para exportar.')
            return
        # Permite elegir la ubicación y el nombre del CSV que Excel puede abrir.
        ruta, _ = QFileDialog.getSaveFileName(
            self, 'Exportar reporte', str(Path.home() / 'reporte_empleados.csv'),
            'Archivos CSV (*.csv)'
        )
        if not ruta:
            return
        if not ruta.casefold().endswith('.csv'):
            ruta += '.csv'
        try:
            # UTF-8 con BOM y separador punto y coma facilitan la apertura en Excel.
            with open(ruta, 'w', newline='', encoding='utf-8-sig') as archivo:
                escritor = csv.writer(archivo, delimiter=';')
                # Escribe los títulos de las columnas de la tabla.
                escritor.writerow([
                    self.tbl_reporte.horizontalHeaderItem(col).text()
                    for col in range(self.tbl_reporte.columnCount())
                ])
                # Escribe solo las filas que están visibles tras aplicar los filtros.
                for fila in range(self.tbl_reporte.rowCount()):
                    escritor.writerow([
                        self.tbl_reporte.item(fila, col).text()
                        if self.tbl_reporte.item(fila, col) else ''
                        for col in range(self.tbl_reporte.columnCount())
                    ])
            QMessageBox.information(self, 'Exportación completada', f'Reporte guardado en:\n{ruta}')
        except OSError as error:
            QMessageBox.critical(self, 'Error de exportación', f'No se pudo guardar el archivo: {error}')

    # Carga los roles disponibles en el selector.
    def _cargar_combo_roles(self):
        try:
            self.cbo_rol.clear()
            self.cbo_rol.addItem('-- Todos los Roles --', 0)
            for rol in self._controlador_rol.obtener_roles():
                self.cbo_rol.addItem(rol.nombre_rol, rol.id_rol)
        except BibliotecaException as error:
            QMessageBox.critical(self, 'Error de Sincronización', f'No se pudieron cargar los roles: {error}')

    # Espera 450 ms desde la última tecla antes de consultar MySQL
    def _al_escribir_busqueda(self, _texto=''):
        """Espera 450 ms desde la última tecla antes de consultar MySQL."""
        self._timer_busqueda.start(450)

    # Restablece los filtros y realiza una sola consulta
    def _limpiar_todos_los_filtros(self):
        """Restablece los filtros y realiza una sola consulta."""
        self._timer_busqueda.stop()
        controles = (self.cbo_rol, self.cbo_turno, self.chk_activos, self.txt_buscar)
        estados = [control.blockSignals(True) for control in controles]
        try:
            self.cbo_rol.setCurrentIndex(0)
            self.cbo_turno.setCurrentIndex(0)
            self.chk_activos.setChecked(False)
            self.txt_buscar.clear()
        finally:
            for control, estado in zip(controles, estados):
                control.blockSignals(estado)
        self._aplicar_filtros()

    # Consulta y muestra los resultados de los filtros actuales.
    def _aplicar_filtros(self, *_args):
        try:
            rol_id = self.cbo_rol.currentData()
            if rol_id is None:
                rol_id = 0
            filas = self._controlador_emp.filtrar_reporte(int(rol_id), self.cbo_turno.currentText(), self.chk_activos.isChecked(), self.txt_buscar.text())
            self._renderizar_tabla(filas)
            self._actualizar_feedback_ux(len(filas))
        except BibliotecaException as error:
            self.lbl_contador.setText(f'Error al consultar datos: {error}')

    # Actualiza filas, preserva su ID y aplica ordenamiento y colores
    def _renderizar_tabla(self, lista):
        """Actualiza filas, preserva su ID y aplica ordenamiento y colores."""
        self.tbl_reporte.setSortingEnabled(False)
        self.tbl_reporte.clearSelection()
        self.tbl_reporte.setRowCount(0)
        columnas = ('codigo_empleado', 'numero_documento', 'nombre_completo', 'cargo', 'turno', 'rol', 'estado')
        for fila_idx, empleado in enumerate(lista):
            self.tbl_reporte.insertRow(fila_idx)
            es_inactivo = str(empleado.get('estado', '')).casefold() == 'inactivo'
            for col_idx, clave in enumerate(columnas):
                valor = empleado.get(clave)
                item = QTableWidgetItem('' if valor is None else str(valor))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if col_idx in (0, 1, 4, 5, 6):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                if es_inactivo:
                    item.setForeground(QBrush(QColor(140, 140, 140)))
                    fuente = item.font()
                    fuente.setItalic(True)
                    item.setFont(fuente)
                elif col_idx == 6:
                    item.setForeground(QBrush(QColor(0, 128, 0)))
                if col_idx == 0:
                    item.setData(99, empleado.get('id_usuario'))
                self.tbl_reporte.setItem(fila_idx, col_idx, item)
        self.tbl_reporte.setSortingEnabled(True)

    # Actualiza el contador y el mensaje de resultados.
    def _actualizar_feedback_ux(self, total):
        if total == 0:
            self.lbl_contador.setText('No se encontraron colaboradores con los filtros aplicados.')
            self.lbl_detalle_empleado.setText('Sin selección activa.')
        elif total == 1:
            self.lbl_contador.setText('Mostrando 1 colaborador encontrado.')
        else:
            self.lbl_contador.setText(f'Mostrando {total} colaboradores encontrados.')

    # Carga y muestra los detalles del empleado seleccionado.
    def _al_seleccionar_fila(self):
        fila = self.tbl_reporte.currentRow()
        if fila < 0:
            self.lbl_detalle_empleado.setText('Seleccione un registro para ver sus detalles.')
            return
        item_codigo = self.tbl_reporte.item(fila, 0)
        if item_codigo is None:
            return
        id_usuario = item_codigo.data(99)
        if id_usuario is None:
            return
        try:
            datos = self._controlador_emp.obtener_empleado_por_id(int(id_usuario))
            self.lbl_detalle_empleado.setText(f"Colaborador: {datos.get('apellidos', '')}, {datos.get('nombres', '')} | Usuario de acceso: {datos.get('username', '')} | Cargo: {datos.get('cargo', '')} ({datos.get('turno', '')})")
        except BibliotecaException as error:
            self.lbl_detalle_empleado.setText(f'No se pudo cargar la ficha: {error}')

    def _exportar_a_excel(self):
        """Exporta los registros visibles/filtrados de la grilla a un archivo CSV para Excel."""
        total_filas = self.tbl_reporte.rowCount()
        if total_filas == 0:
            QMessageBox.warning(self, 'Sin Datos', 'No hay registros filtrados en la tabla para exportar.')
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            'Guardar Reporte en Excel (CSV)',
            'Reporte_Filtrado.csv',
            'Archivo CSV para Excel (*.csv)'
        )
        if not ruta:
            return

        try:
            total_cols = self.tbl_reporte.columnCount()
            cabeceras = [
                self.tbl_reporte.horizontalHeaderItem(col).text()
                for col in range(total_cols)
            ]

            with open(ruta, mode='w', newline='', encoding='utf-8-sig') as archivo:
                escritor = csv.writer(archivo, delimiter=';')
                escritor.writerow(cabeceras)

                for fila in range(total_filas):
                    datos_fila = [
                        self.tbl_reporte.item(fila, col).text()
                        if self.tbl_reporte.item(fila, col) else ''
                        for col in range(total_cols)
                    ]
                    escritor.writerow(datos_fila)

            QMessageBox.information(
                self, 'Exportación Exitosa',
                f'Se exportaron {total_filas} registros correctamente.'
            )
        except PermissionError:
            QMessageBox.critical(
                self, 'Archivo Abierto',
                'Cierre el archivo en Excel antes de volver a exportarlo.'
            )
        except Exception as error:
            QMessageBox.critical(self, 'Error', f'No se pudo exportar el archivo: {error}')

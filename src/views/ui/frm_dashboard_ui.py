# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'frm_dashboard.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGroupBox, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_DashboardForm(object):
    def setupUi(self, DashboardForm):
        if not DashboardForm.objectName():
            DashboardForm.setObjectName(u"DashboardForm")
        DashboardForm.resize(960, 580)
        DashboardForm.setMinimumSize(QSize(800, 500))
        self.verticalLayout = QVBoxLayout(DashboardForm)
        self.verticalLayout.setSpacing(12)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.layout_cabecera = QHBoxLayout()
        self.layout_cabecera.setObjectName(u"layout_cabecera")
        self.lbl_titulo = QLabel(DashboardForm)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.layout_cabecera.addWidget(self.lbl_titulo)

        self.spacer_cabecera = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_cabecera.addItem(self.spacer_cabecera)

        self.btn_nuevo_tx = QPushButton(DashboardForm)
        self.btn_nuevo_tx.setObjectName(u"btn_nuevo_tx")

        self.layout_cabecera.addWidget(self.btn_nuevo_tx)


        self.verticalLayout.addLayout(self.layout_cabecera)

        self.grp_filtros = QGroupBox(DashboardForm)
        self.grp_filtros.setObjectName(u"grp_filtros")
        self.layout_filtros = QHBoxLayout(self.grp_filtros)
        self.layout_filtros.setObjectName(u"layout_filtros")
        self.lbl_rol = QLabel(self.grp_filtros)
        self.lbl_rol.setObjectName(u"lbl_rol")

        self.layout_filtros.addWidget(self.lbl_rol)

        self.cbo_rol = QComboBox(self.grp_filtros)
        self.cbo_rol.setObjectName(u"cbo_rol")

        self.layout_filtros.addWidget(self.cbo_rol)

        self.lbl_turno = QLabel(self.grp_filtros)
        self.lbl_turno.setObjectName(u"lbl_turno")

        self.layout_filtros.addWidget(self.lbl_turno)

        self.cbo_turno = QComboBox(self.grp_filtros)
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.setObjectName(u"cbo_turno")

        self.layout_filtros.addWidget(self.cbo_turno)

        self.chk_activos = QCheckBox(self.grp_filtros)
        self.chk_activos.setObjectName(u"chk_activos")

        self.layout_filtros.addWidget(self.chk_activos)


        self.verticalLayout.addWidget(self.grp_filtros)

        self.layout_kpis = QHBoxLayout()
        self.layout_kpis.setObjectName(u"layout_kpis")
        self.frame_kpi_total = QFrame(DashboardForm)
        self.frame_kpi_total.setObjectName(u"frame_kpi_total")
        self.frame_kpi_total.setFrameShape(QFrame.StyledPanel)
        self.layout_kpi_total = QVBoxLayout(self.frame_kpi_total)
        self.layout_kpi_total.setObjectName(u"layout_kpi_total")
        self.lbl_titulo_total = QLabel(self.frame_kpi_total)
        self.lbl_titulo_total.setObjectName(u"lbl_titulo_total")
        self.lbl_titulo_total.setAlignment(Qt.AlignCenter)

        self.layout_kpi_total.addWidget(self.lbl_titulo_total)

        self.lbl_kpi_total = QLabel(self.frame_kpi_total)
        self.lbl_kpi_total.setObjectName(u"lbl_kpi_total")
        self.lbl_kpi_total.setAlignment(Qt.AlignCenter)

        self.layout_kpi_total.addWidget(self.lbl_kpi_total)


        self.layout_kpis.addWidget(self.frame_kpi_total)

        self.frame_kpi_activos = QFrame(DashboardForm)
        self.frame_kpi_activos.setObjectName(u"frame_kpi_activos")
        self.frame_kpi_activos.setFrameShape(QFrame.StyledPanel)
        self.layout_kpi_activos = QVBoxLayout(self.frame_kpi_activos)
        self.layout_kpi_activos.setObjectName(u"layout_kpi_activos")
        self.lbl_titulo_activos = QLabel(self.frame_kpi_activos)
        self.lbl_titulo_activos.setObjectName(u"lbl_titulo_activos")
        self.lbl_titulo_activos.setAlignment(Qt.AlignCenter)

        self.layout_kpi_activos.addWidget(self.lbl_titulo_activos)

        self.lbl_kpi_activos = QLabel(self.frame_kpi_activos)
        self.lbl_kpi_activos.setObjectName(u"lbl_kpi_activos")
        self.lbl_kpi_activos.setAlignment(Qt.AlignCenter)

        self.layout_kpi_activos.addWidget(self.lbl_kpi_activos)


        self.layout_kpis.addWidget(self.frame_kpi_activos)

        self.frame_kpi_inactivos = QFrame(DashboardForm)
        self.frame_kpi_inactivos.setObjectName(u"frame_kpi_inactivos")
        self.frame_kpi_inactivos.setFrameShape(QFrame.StyledPanel)
        self.layout_kpi_inactivos = QVBoxLayout(self.frame_kpi_inactivos)
        self.layout_kpi_inactivos.setObjectName(u"layout_kpi_inactivos")
        self.lbl_titulo_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_titulo_inactivos.setObjectName(u"lbl_titulo_inactivos")
        self.lbl_titulo_inactivos.setAlignment(Qt.AlignCenter)

        self.layout_kpi_inactivos.addWidget(self.lbl_titulo_inactivos)

        self.lbl_kpi_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_kpi_inactivos.setObjectName(u"lbl_kpi_inactivos")
        self.lbl_kpi_inactivos.setAlignment(Qt.AlignCenter)

        self.layout_kpi_inactivos.addWidget(self.lbl_kpi_inactivos)


        self.layout_kpis.addWidget(self.frame_kpi_inactivos)


        self.verticalLayout.addLayout(self.layout_kpis)

        self.layout_graficos = QHBoxLayout()
        self.layout_graficos.setObjectName(u"layout_graficos")
        self.frame_grafico_estado = QFrame(DashboardForm)
        self.frame_grafico_estado.setObjectName(u"frame_grafico_estado")
        self.frame_grafico_estado.setFrameShape(QFrame.StyledPanel)
        self.frame_grafico_estado.setMinimumSize(QSize(0, 220))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(self.frame_grafico_estado.sizePolicy().hasHeightForWidth())
        self.frame_grafico_estado.setSizePolicy(sizePolicy)

        self.layout_graficos.addWidget(self.frame_grafico_estado)

        self.frame_grafico_turnos = QFrame(DashboardForm)
        self.frame_grafico_turnos.setObjectName(u"frame_grafico_turnos")
        self.frame_grafico_turnos.setFrameShape(QFrame.StyledPanel)
        self.frame_grafico_turnos.setMinimumSize(QSize(0, 220))
        sizePolicy.setHeightForWidth(self.frame_grafico_turnos.sizePolicy().hasHeightForWidth())
        self.frame_grafico_turnos.setSizePolicy(sizePolicy)

        self.layout_graficos.addWidget(self.frame_grafico_turnos)


        self.verticalLayout.addLayout(self.layout_graficos)


        self.retranslateUi(DashboardForm)

        QMetaObject.connectSlotsByName(DashboardForm)
    # setupUi

    def retranslateUi(self, DashboardForm):
        DashboardForm.setWindowTitle(QCoreApplication.translate("DashboardForm", u"Tablero Gerencial de Personal", None))
        self.lbl_titulo.setText(QCoreApplication.translate("DashboardForm", u"Tablero Gerencial y Estad\u00edsticas de Personal", None))
        self.lbl_titulo.setStyleSheet(QCoreApplication.translate("DashboardForm", u"font-size: 14pt; font-weight: bold;", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("DashboardForm", u"+ Registrar Colaborador (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("DashboardForm", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.lbl_rol.setText(QCoreApplication.translate("DashboardForm", u"Rol:", None))
        self.lbl_turno.setText(QCoreApplication.translate("DashboardForm", u"Turno:", None))
        self.cbo_turno.setItemText(0, QCoreApplication.translate("DashboardForm", u"TODOS", None))
        self.cbo_turno.setItemText(1, QCoreApplication.translate("DashboardForm", u"Ma\u00f1ana", None))
        self.cbo_turno.setItemText(2, QCoreApplication.translate("DashboardForm", u"Tarde", None))
        self.cbo_turno.setItemText(3, QCoreApplication.translate("DashboardForm", u"Noche", None))
        self.cbo_turno.setItemText(4, QCoreApplication.translate("DashboardForm", u"Completo", None))

        self.chk_activos.setText(QCoreApplication.translate("DashboardForm", u"Mostrar solo personal activo", None))
        self.lbl_titulo_total.setText(QCoreApplication.translate("DashboardForm", u"Total de personal", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("DashboardForm", u"0", None))
        self.lbl_kpi_total.setStyleSheet(QCoreApplication.translate("DashboardForm", u"font-size: 22pt; font-weight: bold;", None))
        self.lbl_titulo_activos.setText(QCoreApplication.translate("DashboardForm", u"Personal activo", None))
        self.lbl_kpi_activos.setText(QCoreApplication.translate("DashboardForm", u"0", None))
        self.lbl_kpi_activos.setStyleSheet(QCoreApplication.translate("DashboardForm", u"font-size: 22pt; font-weight: bold;", None))
        self.lbl_titulo_inactivos.setText(QCoreApplication.translate("DashboardForm", u"Personal inactivo", None))
        self.lbl_kpi_inactivos.setText(QCoreApplication.translate("DashboardForm", u"0", None))
        self.lbl_kpi_inactivos.setStyleSheet(QCoreApplication.translate("DashboardForm", u"font-size: 22pt; font-weight: bold;", None))
    # retranslateUi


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

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(960, 580)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.hl_cabecera = QHBoxLayout()
        self.hl_cabecera.setObjectName(u"hl_cabecera")
        self.lbl_titulo = QLabel(Form)
        self.lbl_titulo.setObjectName(u"lbl_titulo")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lbl_titulo.setFont(font)

        self.hl_cabecera.addWidget(self.lbl_titulo)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.hl_cabecera.addItem(self.horizontalSpacer)

        self.btn_nuevo_tx = QPushButton(Form)
        self.btn_nuevo_tx.setObjectName(u"btn_nuevo_tx")

        self.hl_cabecera.addWidget(self.btn_nuevo_tx)


        self.verticalLayout.addLayout(self.hl_cabecera)

        self.grp_filtros = QGroupBox(Form)
        self.grp_filtros.setObjectName(u"grp_filtros")
        self.hl_filtros = QHBoxLayout(self.grp_filtros)
        self.hl_filtros.setObjectName(u"hl_filtros")
        self.lbl_rol = QLabel(self.grp_filtros)
        self.lbl_rol.setObjectName(u"lbl_rol")

        self.hl_filtros.addWidget(self.lbl_rol)

        self.cbo_rol = QComboBox(self.grp_filtros)
        self.cbo_rol.setObjectName(u"cbo_rol")

        self.hl_filtros.addWidget(self.cbo_rol)

        self.lbl_turno = QLabel(self.grp_filtros)
        self.lbl_turno.setObjectName(u"lbl_turno")

        self.hl_filtros.addWidget(self.lbl_turno)

        self.cbo_turno = QComboBox(self.grp_filtros)
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.addItem("")
        self.cbo_turno.setObjectName(u"cbo_turno")

        self.hl_filtros.addWidget(self.cbo_turno)

        self.chk_activos = QCheckBox(self.grp_filtros)
        self.chk_activos.setObjectName(u"chk_activos")

        self.hl_filtros.addWidget(self.chk_activos)


        self.verticalLayout.addWidget(self.grp_filtros)

        self.hl_kpis = QHBoxLayout()
        self.hl_kpis.setObjectName(u"hl_kpis")
        self.frame_kpi_total = QFrame(Form)
        self.frame_kpi_total.setObjectName(u"frame_kpi_total")
        self.frame_kpi_total.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_kpi_total = QVBoxLayout(self.frame_kpi_total)
        self.vl_kpi_total.setObjectName(u"vl_kpi_total")
        self.lbl_titulo_total = QLabel(self.frame_kpi_total)
        self.lbl_titulo_total.setObjectName(u"lbl_titulo_total")
        self.lbl_titulo_total.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_total.addWidget(self.lbl_titulo_total)

        self.lbl_kpi_total = QLabel(self.frame_kpi_total)
        self.lbl_kpi_total.setObjectName(u"lbl_kpi_total")
        font1 = QFont()
        font1.setPointSize(22)
        font1.setBold(True)
        self.lbl_kpi_total.setFont(font1)
        self.lbl_kpi_total.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_total.addWidget(self.lbl_kpi_total)


        self.hl_kpis.addWidget(self.frame_kpi_total)

        self.frame_kpi_activos = QFrame(Form)
        self.frame_kpi_activos.setObjectName(u"frame_kpi_activos")
        self.frame_kpi_activos.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_kpi_activos = QVBoxLayout(self.frame_kpi_activos)
        self.vl_kpi_activos.setObjectName(u"vl_kpi_activos")
        self.lbl_titulo_activos = QLabel(self.frame_kpi_activos)
        self.lbl_titulo_activos.setObjectName(u"lbl_titulo_activos")
        self.lbl_titulo_activos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_activos.addWidget(self.lbl_titulo_activos)

        self.lbl_kpi_activos = QLabel(self.frame_kpi_activos)
        self.lbl_kpi_activos.setObjectName(u"lbl_kpi_activos")
        self.lbl_kpi_activos.setFont(font1)
        self.lbl_kpi_activos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_activos.addWidget(self.lbl_kpi_activos)


        self.hl_kpis.addWidget(self.frame_kpi_activos)

        self.frame_kpi_inactivos = QFrame(Form)
        self.frame_kpi_inactivos.setObjectName(u"frame_kpi_inactivos")
        self.frame_kpi_inactivos.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_kpi_inactivos = QVBoxLayout(self.frame_kpi_inactivos)
        self.vl_kpi_inactivos.setObjectName(u"vl_kpi_inactivos")
        self.lbl_titulo_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_titulo_inactivos.setObjectName(u"lbl_titulo_inactivos")
        self.lbl_titulo_inactivos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_inactivos.addWidget(self.lbl_titulo_inactivos)

        self.lbl_kpi_inactivos = QLabel(self.frame_kpi_inactivos)
        self.lbl_kpi_inactivos.setObjectName(u"lbl_kpi_inactivos")
        self.lbl_kpi_inactivos.setFont(font1)
        self.lbl_kpi_inactivos.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vl_kpi_inactivos.addWidget(self.lbl_kpi_inactivos)


        self.hl_kpis.addWidget(self.frame_kpi_inactivos)


        self.verticalLayout.addLayout(self.hl_kpis)

        self.hl_graficos = QHBoxLayout()
        self.hl_graficos.setObjectName(u"hl_graficos")
        self.frame_grafico_estado = QFrame(Form)
        self.frame_grafico_estado.setObjectName(u"frame_grafico_estado")
        self.frame_grafico_estado.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_grafico_estado = QVBoxLayout(self.frame_grafico_estado)
        self.vl_grafico_estado.setObjectName(u"vl_grafico_estado")

        self.hl_graficos.addWidget(self.frame_grafico_estado)

        self.frame_grafico_turnos = QFrame(Form)
        self.frame_grafico_turnos.setObjectName(u"frame_grafico_turnos")
        self.frame_grafico_turnos.setFrameShape(QFrame.Shape.StyledPanel)
        self.vl_grafico_turnos = QVBoxLayout(self.frame_grafico_turnos)
        self.vl_grafico_turnos.setObjectName(u"vl_grafico_turnos")

        self.hl_graficos.addWidget(self.frame_grafico_turnos)


        self.verticalLayout.addLayout(self.hl_graficos)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Tablero Gerencial de Personal", None))
        self.lbl_titulo.setText(QCoreApplication.translate("Form", u"Tablero Gerencial y Estad\u00edsticas de Personal", None))
        self.btn_nuevo_tx.setText(QCoreApplication.translate("Form", u"+ Registrar Colaborador (TX)", None))
        self.grp_filtros.setTitle(QCoreApplication.translate("Form", u"Filtros Din\u00e1micos de Segmentaci\u00f3n", None))
        self.lbl_rol.setText(QCoreApplication.translate("Form", u"Rol:", None))
        self.lbl_turno.setText(QCoreApplication.translate("Form", u"Turno:", None))
        self.cbo_turno.setItemText(0, QCoreApplication.translate("Form", u"TODOS", None))
        self.cbo_turno.setItemText(1, QCoreApplication.translate("Form", u"Ma\u00f1ana", None))
        self.cbo_turno.setItemText(2, QCoreApplication.translate("Form", u"Tarde", None))
        self.cbo_turno.setItemText(3, QCoreApplication.translate("Form", u"Noche", None))
        self.cbo_turno.setItemText(4, QCoreApplication.translate("Form", u"Completo", None))

        self.chk_activos.setText(QCoreApplication.translate("Form", u"Mostrar solo personal activo", None))
        self.lbl_titulo_total.setText(QCoreApplication.translate("Form", u"Total de Personal", None))
        self.lbl_kpi_total.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_titulo_activos.setText(QCoreApplication.translate("Form", u"Personal Activo", None))
        self.lbl_kpi_activos.setText(QCoreApplication.translate("Form", u"0", None))
        self.lbl_titulo_inactivos.setText(QCoreApplication.translate("Form", u"Personal Inactivo", None))
        self.lbl_kpi_inactivos.setText(QCoreApplication.translate("Form", u"0", None))
    # retranslateUi


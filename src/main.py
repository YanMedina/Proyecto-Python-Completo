# Punto de entrada que inicia la aplicación y muestra el acceso al sistema.

import sys
from PySide6.QtWidgets import QApplication, QDialog
from views.login_dialog import LoginDialog
from views.main_window import MainWindow

import utils.transport
import utils.session
# Inicia la aplicación y controla su ciclo principal.
def principal():
    aplicacion = QApplication(sys.argv)
    aplicacion.setStyle('Fusion')
    cuadro_login = LoginDialog()
    if cuadro_login.exec() == QDialog.DialogCode.Accepted:
        ventana_principal = MainWindow(usuario_actual=cuadro_login.usuario_autenticado)
        ventana_principal.show()
        sys.exit(aplicacion.exec())
    else:
        sys.exit(0)


# Ejecuta el programa cuando este archivo se inicia directamente.
if __name__ == '__main__':
    principal()

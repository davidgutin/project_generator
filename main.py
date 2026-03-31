import sys
from PySide6.QtWidgets import QApplication
from ui import MainWindow

"""Función principal del programa"""
def main():
    app = QApplication(sys.argv)
    win = MainWindow()
    win.resize(350, 400)
    win.show()

    return app.exec()
"""Ejecutamos la aplicación"""

if __name__ == "__main__":
    main()     
from PySide6.QtWidgets import QMainWindow, QWidget,  QVBoxLayout, QLabel, QLineEdit, QPushButton, QFileDialog, QMessageBox   
from PySide6.QtGui import QPixmap     
from pathlib import Path    
from PySide6.QtCore import Qt
import sys

#🔹 Importamos la función de creación de carpetas
def resource_path(relative_path: str) -> Path:
    """Devuelve la ruta correcta tanto en desarrollo como en .exe"""
    if hasattr(sys, '_MEIPASS'):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parent / relative_path

from folders import create_project

class MainWindow(QMainWindow):

    """Ventana principal de la aplicación
Configuración de la interfaz gráfica
Diseño vertical para organizar los widgets
Carga y muestra la imagen del icono de carpeta"""

    def __init__(self) -> None: 
        super().__init__()

        self.setWindowTitle("Blender Starter")

        #BASE
        root_widget = QWidget()
        self.setCentralWidget(root_widget)

        #VERTICAL LAYOUT
        layout = QVBoxLayout(root_widget)

        #IMAGE
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        image_path = resource_path("img/Folder_Icon2.jpg")  

        if image_path.exists():
            pix = QPixmap(str(image_path))
            pix = pix.scaled(350, 350, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(pix)
        else:
            self.image_label.setText("Image not found") 

        layout.addWidget(self.image_label)

        #ROOT FOLDER
        layout.addWidget(QLabel("Root Folder:"))
        self.root_edit = QLineEdit()
        layout.addWidget(self.root_edit)
        self.root_edit.setPlaceholderText("Enter root directory path")

        self.browse_button = QPushButton("Browse")
        self.browse_button.clicked.connect(self.on_browse)
        layout.addWidget(self.browse_button)

        #CREATE PROJECT
        layout.addWidget(QLabel("Project Name:"))
        self.project_name_edit = QLineEdit()
        self.project_name_edit.setPlaceholderText("Enter project name")
        layout.addWidget(self.project_name_edit)

        create_button = QPushButton("Create Project")
        create_button.clicked.connect(self.on_create)
        layout.addWidget(create_button)
                        
    #CREATE BUTTON 
    def on_browse(self) -> None:
        directory = QFileDialog.getExistingDirectory(self, "Select Root Directory")
        
        if directory:
            self.root_edit.setText(directory)

    def on_create(self) -> None:
        root_text = self.root_edit.text()
        name_text = self.project_name_edit.text()

        try:
         project_dir = create_project(root_text, name_text)
        
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
            return
        
        QMessageBox.information(self, "Success", f"Project created at:\n{project_dir}")
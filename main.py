import os
import sys

if sys.platform.startswith('linux'):
    #setting default values for QT_QPA_PLATFORM and GDK_BACKEND since my XDG_SESSOIN_TYPE is wayland
    os.environ["QT_QPA_PLATFORM"] = "wayland;xcb"
    os.environ["GDK_BACKEND"] = "wayland,x11"


from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
from PyQt6.QtCore import QSize

class SignSyncApp(QMainWindow):

    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SignSyncAppliaction")
        self.setMinimumSize(QSize(640,420))

        main_layout = QVBoxLayout()
        central_widget = QWidget()

        main_layout.addWidget(central_widget)

        self.setCentralWidget(central_widget)
    

app = QApplication(sys.argv)
window = SignSyncApp()
window.show()
app.exec()


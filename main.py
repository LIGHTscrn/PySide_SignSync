import os
import sys

if sys.platform.startswith('linux'):
    #setting default values for QT_QPA_PLATFORM and GDK_BACKEND since my XDG_SESSOIN_TYPE is wayland
    os.environ["QT_QPA_PLATFORM"] = "xcb"
    os.environ["GDK_BACKEND"] = "x11"


from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import QSize

class SignSyncApp(QMainWindow):

    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SignSyncAppliaction")
        self.setMinimumSize(QSize(640,420))

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
    
        main_layout = QVBoxLayout()

app = QApplication(sys.argv)
window = SignSyncApp()
window.show()
app.exec()


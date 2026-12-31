import os
import sys

if sys.platform.startswith('linux'):
    #setting default values for QT_QPA_PLATFORM and GDK_BACKEND since my XDG_SESSOIN_TYPE is wayland
    os.environ["QT_QPA_PLATFORM"] = "xcb"
    os.environ["GDK_BACKEND"] = "x11"


from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import QSize

from intelligent_input import YouTubeURLValidator, YouTubeMetadataExtractor

class SignSyncApp(QMainWindow):

    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SignSyncApplication")
        self.setMinimumSize(QSize(640,420))

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
    
        main_layout = QVBoxLayout(central_widget)

        row1 = self.get_row1()
        main_layout.addLayout(row1)

        self.customize_status_bar()
    
    def get_row1(self) -> QHBoxLayout:
        row_layout = QHBoxLayout()

        self.label = QLabel("URL:")
        self.url_input = QLineEdit("")
        self.url_input.setPlaceholderText("Enter URL here...")
        self.fetch_btn = QPushButton("Fetch")

        self.url_input.returnPressed.connect(self.process_url)
        self.fetch_btn.clicked.connect(self.process_url)

        row_layout.addWidget(self.label)
        row_layout.addWidget(self.url_input)
        row_layout.addWidget(self.fetch_btn)

        return row_layout
    
    def process_url(self):
        self.statusBar().clearMessage()
        self.grey_connecting_status()

        text = self.url_input.text()
        if not text:
            self.statusBar().showMessage("Enter URL")
            self.red_disconnected_status()
        else:
            validator = YouTubeURLValidator()
            validation_result = validator.validate(text)

            if validation_result["valid"] is False:
                self.statusBar().showMessage("Error parsing URL")
                self.red_disconnected_status()
                self.url_input.setText("")
        
            elif validation_result["valid"] is True:
                extractor = YouTubeMetadataExtractor()
                normalized_url = validation_result["normalized_url"]

                metadata = extractor.extract(normalized_url)

                if metadata.get("success") is not True:
                    self.statusBar().showMessage("Error extraction metadata from URL")
                    self.url_input.setText("")
                    self.red_disconnected_status()
                else:
                    self.green_connected_status()
            
        
    
    def green_connected_status(self):
        self.conn_label.setText("● Connected")
        self.conn_label.setStyleSheet("color:#008000;")
    
    def grey_connecting_status(self):
        self.conn_label.setText("● Processing")
        self.conn_label.setStyleSheet("color:#808080;")
    
    def red_disconnected_status(self):
        self.conn_label.setText("● Disconnected")
        self.conn_label.setStyleSheet("color:#FF0000;")

    def customize_status_bar(self):
        status = self.statusBar()
        status.setSizeGripEnabled(False)
        status.setStyleSheet("""
            QStatusBar {
                background-color: #1e1e2e;
                color: #cdd6f4;
                border-top: 1px solid #313244;
                font-size: 12px;
            }
            QStatusBar::item {
                border: none;
            }
        """)

        # Save widgets with 'self.' so you can update them later
        self.conn_label = QLabel("● Disconnected")
        self.conn_label.setStyleSheet("color: #FF0000; padding-right: 10px;")
        status.addPermanentWidget(self.conn_label)

        # Set initial message
        status.showMessage("Ready")
        
    





app = QApplication(sys.argv)
window = SignSyncApp()
window.show()
app.exec()


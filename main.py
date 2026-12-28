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
        
        self.setWindowTitle("SignSyncAppliaction")
        self.setMinimumSize(QSize(640,420))

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
    
        main_layout = QVBoxLayout(central_widget)

        row1 = self.get_row1()
        main_layout.addLayout(row1)
    
    def get_row1(self) -> QHBoxLayout:
        row_layout = QHBoxLayout()

        self.label = QLabel("URL:")
        self.url_input = QLineEdit("")
        self.fetch_btn = QPushButton("Fetch")

        self.url_input.returnPressed.connect(self.process_url)
        self.fetch_btn.clicked.connect(self.process_url)

        row_layout.addWidget(self.label)
        row_layout.addWidget(self.url_input)
        row_layout.addWidget(self.fetch_btn)

        return row_layout
    
    def process_url(self):
        text = self.url_input.text()
        if not text:
            self.url_input.setPlaceholderText("Enter URL here...")

        validator = YouTubeURLValidator()
        validation_result = validator.validate(text)
        if validation_result["valid"] is False:
            self.url_input.setPlaceholderText("Error parsing URL")
        
        elif validation_result["valid"] is True:
            extractor = YouTubeMetadataExtractor()
            normalized_url = validation_result["normalized_url"]

            metadata = extractor.extract(normalized_url)

            if metadata.get("success") is not True:
                self.url_input.setPlaceholderText("Error extraction metadata from URL")


        
    





app = QApplication(sys.argv)
window = SignSyncApp()
window.show()
app.exec()


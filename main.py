import os
import sys

if sys.platform.startswith('linux'):
    #setting default values for QT_QPA_PLATFORM and GDK_BACKEND since my XDG_SESSOIN_TYPE is wayland
    os.environ["QT_QPA_PLATFORM"] = "xcb"
    os.environ["GDK_BACKEND"] = "x11"


from PySide6.QtWidgets import (
QApplication, QMainWindow, QWidget, 
QVBoxLayout, QHBoxLayout, QLabel, 
QLineEdit, QPushButton, QFrame,
)
import vlc
from PySide6.QtCore import QSize, Qt

from intelligent_input import YouTubeURLValidator, YouTubeMetadataExtractor


class SignSyncApp(QMainWindow):

    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SignSyncApplication")
        self.setMinimumSize(QSize(1000,600))

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
    
        main_layout = QVBoxLayout(central_widget)

        #setup vlc , will probably move to an initialization funciton when more are included
        self.vlc_setup()

        row1 = self.get_row1()
        main_layout.addLayout(row1,2)

        row2 = self.get_row2()
        main_layout.addLayout(row2,6)

        row3 = self.get_row3()
        main_layout.addLayout(row3)

        self.customize_status_bar()
    

    def get_row1(self) -> QHBoxLayout:
        row1_layout = QHBoxLayout()

        self.label = QLabel("URL:")
        self.url_input = QLineEdit("")
        self.url_input.setPlaceholderText("Enter URL here...")
        self.fetch_btn = QPushButton("Fetch")

        self.url_input.returnPressed.connect(self.process_url)
        self.fetch_btn.clicked.connect(self.process_url)

        row1_layout.addWidget(self.label)
        row1_layout.addWidget(self.url_input)
        row1_layout.addWidget(self.fetch_btn)

        return row1_layout

    
    def process_url(self):
        self.statusBar().clearMessage()
        self.grey_connecting_status()

        QApplication.processEvents()

        text = self.url_input.text().strip()
        if not text:
            self.statusBar().showMessage("Enter URL")
            self.red_disconnected_status()
            return
        validator = YouTubeURLValidator()
        validation_result = validator.validate(text)

        if validation_result["valid"] is False:
            self.statusBar().showMessage("Error parsing URL")
            self.red_disconnected_status()
            return
        
        extractor = YouTubeMetadataExtractor()
        normalized_url = validation_result["normalized_url"]

        metadata = extractor.extract(normalized_url)

        if metadata.get("success") is not True:
            self.statusBar().showMessage("Error extracting metadata from URL")
            self.red_disconnected_status()
            return
        
        self.green_connected_status()

    def toggle_input(self):
        self.fetch_btn.setEnabled(not self.fetch_btn.isEnabled())
        self.url_input.setEnabled(not self.url_input.isEnabled())



    def get_row2(self) -> QHBoxLayout:
        row2_layout = QHBoxLayout()

        video_frame_layout = QVBoxLayout()

        self.video_frame = self.get_video_frame()
        video_controls = self.get_video_controls()
        video_frame_layout.addWidget(self.video_frame)
        video_frame_layout.addLayout(video_controls)

        avatar_frame = self.get_avatar_frame()

        row2_layout.addLayout(video_frame_layout)
        row2_layout.addWidget(avatar_frame)

        return row2_layout

    
    #Temperory QFrame ,i will change it later to QWebEngineView
    def get_avatar_frame(self) -> QFrame:
        frame = QFrame()
        frame.setStyleSheet("background:#F08080;")
        frame.setMinimumSize(480,270)
        return frame

    
    def get_video_frame(self) -> QFrame:
        frame = QFrame()
        frame.setMinimumSize(480,270)
        frame.setStyleSheet("background:#808080;")

        return frame

    def vlc_setup(self):
        if sys.platform.startswith("linux"):
            self.instance = vlc.Instance("--no-xlib")
        else:
            self.instance = vlc.Instance()
        
        if self.instance is None:
            raise RuntimeError("Failed to initialize VLC instance. Ensure VLC is installed")

        self.mediaplayer = self.instance.media_player_new()

    
    def get_video_controls(self) -> QHBoxLayout:
        control_layout = QHBoxLayout()

        play = QPushButton("Play")
        pause = QPushButton("Pause")
        stop = QPushButton("Stop")

        play.clicked.connect(self.play_video)
        pause.clicked.connect(self.pause_video)
        stop.clicked.connect(self.stop_video)

        control_layout.addWidget(play)
        control_layout.addWidget(pause)
        control_layout.addWidget(stop)

        return control_layout
    
    def play_video(self):
        self.mediaplayer.play()
    
    def pause_video(self):
        if self.mediaplayer.is_playing():
            self.mediaplayer.pause()
    
    def stop_video(self):
        self.mediaplayer.stop()


    
    #Returns a horizontal layout containing space for synced subtitles
    def get_row3(self)-> QHBoxLayout:
        row3_layout = QHBoxLayout()

        self.subtitles_label = QLabel("Lorem Ipsum")
        self.subtitles_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitles_label.setWordWrap(True)
        self.subtitles_label.setFixedHeight(50)

        row3_layout.addWidget(self.subtitles_label)
        return row3_layout
    

    

        
    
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


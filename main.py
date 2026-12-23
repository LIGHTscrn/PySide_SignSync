import os
import sys

if sys.platform.startswith('linux'):
    #setting default values for QT_QPA_PLATFORM and GDK_BACKEND since my XDG_SESSOIN_TYPE is wayland
    os.environ["QT_QPA_PLATFORM"] = "wayland;xcb"
    os.environ["GDK_BACKEND"] = "wayland,x11"
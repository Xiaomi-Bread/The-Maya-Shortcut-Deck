from PySide6 import QtWidgets, QtCore

import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance


def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


class ShortCutDeckWindow(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(get_main_maya_win())
        self.setWindowTitle("Maya ShortCut Deck")
        self.setMinimumSize(350, 200)
        self.setWindowFlags(
            self.windowFlags() | QtCore.Qt.Window
        )

def display():
    shortcut_window = ShortCutDeckWindow()
    shortcut_window.show()
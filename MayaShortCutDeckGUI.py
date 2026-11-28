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
        self.setMinimumSize(350, 300)
        self.setMaximumSize(350, 300)
        self.setWindowFlags(
            self.windowFlags() | QtCore.Qt.Window
        )

        layout = QtWidgets.QVBoxLayout(self)
        Start_title = QtWidgets.QLabel("Modeler's Shortcut Deck")
        Start_title.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(Start_title)


        Start_description = QtWidgets.QLabel("Customize tool arrangment")
        Start_description.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(Start_description)

        self.maya_tools = [
            "Freeze Transformations",
            "Combine",
            "Merge",
            "Multi-Cut",
            "Snap to Point",
            "Bevel",
            "Mirror",
            "Center Pivot",
            "Insert Edge Loop",
            "Append to Polygon"
        ]

        dropdown = QtWidgets.QComboBox()
        dropdown.addItems(self.maya_tools)
        dropdown.setCurrentIndex(1)
        layout.addWidget(dropdown)

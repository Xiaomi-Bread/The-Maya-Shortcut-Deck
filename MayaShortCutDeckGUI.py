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

        grid_format = QtWidgets.QGridLayout()
        grid_format.setSpacing(12)
        self.slot_dropdowns = []

        for row in range(3): 
            for column in range(3):
                slot_number = (row * 3) + column + 1
                slot_box = QtWidgets.QGroupBox(f"button{slot_number}")
                slot_layout = QtWidgets.QVBoxLayout(slot_box)

                dropdown = QtWidgets.QComboBox()
                dropdown.addItems(self.maya_tools)
                dropdown.setCurrentIndex(slot_number)
                slot_layout.addWidget(dropdown)

                grid_format.addWidget(
                    slot_box,
                    row,
                    column
                )

        layout.addLayout(grid_format)

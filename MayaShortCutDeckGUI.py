import maya.cmds as cmds

from PySide6 import QtWidgets, QtCore

import maya.OpenMayaUI as omui
from shiboken6 import wrapInstance

import MayaShortCutTools

#--- To keep GUI in the main Maya screen ---

def get_main_maya_win():
    main_win = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)


class ShortCutDeckWindow(QtWidgets.QDialog):  

    def __init__(self):

        #--- Start Menu setup --- 
        super().__init__(get_main_maya_win())
        self.setWindowTitle("Maya ShortCut Deck Menu")
        self.setMinimumSize(550, 300)
        self.setMaximumSize(550, 300)
        self.setWindowFlags(
            self.windowFlags() | QtCore.Qt.Window
        )

        layout = QtWidgets.QVBoxLayout(self)
        Start_description = QtWidgets.QLabel("Customize tool arrangment")
        Start_description.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(Start_description)

        self.maya_tools = [
            "Append to Polygon",
            "Bevel",
            "Center Pivot",
            "Combine",
            "Freeze Transformations",
            "Insert Edge Loop",
            "Merge",
            "Mirror",
            "Multi-Cut",
            "Snap to Grid", 

            #Special Guest
            "Delete History" 
        ]

        self.default_layout = [
            "Append to Polygon",
            "Bevel",
            "Center Pivot",
            "Combine",
            "Freeze Transformations",
            "Insert Edge Loop",
            "Merge",
            "Mirror",
            "Multi-Cut"    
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
                dropdown.setCurrentText(self.default_layout[slot_number -1])
                slot_layout.addWidget(dropdown)

                grid_format.addWidget(
                    slot_box,
                    row,
                    column
                )

                self.slot_dropdowns.append(dropdown)

        #--- Buttons for the Start Menu ---

        layout.addLayout(grid_format)
        button_format = QtWidgets.QHBoxLayout()

        Default_button = QtWidgets.QPushButton("Reset Arragnment")
        Default_button.clicked.connect(self.reset_layout)
        button_format.addWidget(Default_button)

        Save_button = QtWidgets.QPushButton("Save Arrangement")
        Save_button.clicked.connect(self.save_layout)
        button_format.addWidget(Save_button)

        Launch_button = QtWidgets.QPushButton("Launch Deck")
        Launch_button.clicked.connect(self.launch_deck)
        button_format.addWidget(Launch_button)

        layout.addLayout(button_format)
        self.load_layout()

    # ---Button functionality--- 

    def reset_layout(self):
        for index, dropdown in enumerate(
            self.slot_dropdowns
        ):
            dropdown.setCurrentText(
                self.default_layout[index]
            )
        self.save_layout()

    def selected_tools(self):
        picked_tools = {}

        for index, dropdown in enumerate(
            self.slot_dropdowns, start=1
            ): 
            picked_tools[index] = dropdown.currentText()

        return picked_tools

    def save_layout(self):
        picked_tools = self.selected_tools()
        for icon_number, tool_name in picked_tools.items():
            option_name = f"MayaShortCut_Button{icon_number}"
            cmds.optionVar(stringValue=(option_name, tool_name))

        print("Your Tool arragnment has been saved!")

    def load_layout(self):
        for index, dropdown in enumerate(self.slot_dropdowns, start=1):
            option_name = f"MayaShortCut_Button{index}"
            if cmds.optionVar(exists=option_name):
                saved_tool = cmds.optionVar(query=option_name)
                if saved_tool in self.maya_tools:
                    dropdown.setCurrentText(saved_tool)

    def launch_deck(self):
        self.picked_tools = self.selected_tools()
        self.deck_window = StreamDeckGUI(self.picked_tools)
        self.deck_window.show()
        self.close()


#--- Actual Shortcut Deck (Stream Deck) set up---
class StreamDeckGUI(QtWidgets.QDialog):

    def __init__(self, selected_tools):
        super().__init__(get_main_maya_win())
        self.setWindowTitle("Modeler's Shortcut Deck")
        self.setMinimumSize(300, 300)
        self.setMaximumSize(300, 300)

        self.selected_tools = selected_tools

        self.button_labels = {
            "Append to Polygon": "Append",
            "Bevel": "Bevel",
            "Center Pivot": "Pivot",
            "Combine": "Combine",
            "Freeze Transformations": "Freeze",
            "Insert Edge Loop": "Edge Loop",
            "Merge": "Merge",
            "Mirror": "Mirror",
            "Multi-Cut": "Multi-Cut",
            "Snap to Grid": "Snap",

            "Delete History": "Del History"
        }

        layout = QtWidgets.QVBoxLayout(self)
        title = QtWidgets.QLabel("Shortcut Deck")
        title.setAlignment(QtCore.Qt.AlignCenter)
        layout.addWidget(title)

        grid_format = QtWidgets.QGridLayout()
        grid_format.setSpacing(10)
        self.icon_buttons = []

        # ---GUI set up---
        for button_number in range(1, 10):
            tool_name = self.selected_tools.get(button_number,"Empty")
            button_text = self.button_labels.get(tool_name, tool_name)

            button = QtWidgets.QPushButton(button_text)
            button.setMinimumSize(90, 80)
            button.setToolTip(tool_name)

            row =(button_number - 1) //3
            column = (button_number -1) % 3

            grid_format.addWidget(button, row, column)
            button.clicked.connect(
                lambda checked=False, number= button_number:
                self.button_clicked(number)
            )

            self.icon_buttons.append(button)

        layout.addLayout(grid_format)

    #--- Make the button usable with maya tools --- 
    def button_clicked(self, button_number):
        tool_name = self.selected_tools[button_number]
        MayaShortCutTools.run_tool(tool_name)
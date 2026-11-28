from PySide6 import QtWidgets, QtCore


class ShortCutDeckWindow(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Maya ShortCut Deck")
        self.setMinimumSize(350, 200)
        self.setWindowFlags(
            self.windowFlags() | QtCore.Qt.Window
        )

from PyQt5.QtWidgets import QApplication, QWidget
import sys

class SudokuApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Sudoku") #nazwa do zmiany
        
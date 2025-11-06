from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt
import sys

class SudokuApp(QWidget):
    def __init__(self):
        super().__init__()
       # self.board = [[0 for _ in range(9)] for _ in range(9)] #a variable storing the state of the board
        self.init_ui()

    def center(self):
        frame = self.frameGeometry()
        center_point = QApplication.desktop().screenGeometry().center()
        frame.moveCenter(center_point)
        self.move(frame.topLeft())

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_F11:
            if self.isFullScreen():
                self.showNormal()
                self.setGeometry(100, 100, 1280, 720)
                self.center() 

            else:
                self.showFullScreen()
        elif event.key() == Qt.Key_Escape and self.isFullScreen():
            self.showNormal()


    def init_ui(self):
        self.setWindowTitle("Sudoku") #rename needed
        self.showFullScreen()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SudokuApp()
    sys.exit(app.exec_())
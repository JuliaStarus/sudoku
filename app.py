from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtGui import QPixmap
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
                self.setFixedSize(1280, 720)
                self.center() 

            else:
                self.showFullScreen()
        elif event.key() == Qt.Key_Escape and self.isFullScreen():
            self.showNormal()
            self.setFixedSize(1280, 720)
            self.center()


    def init_ui(self):
        self.setWindowTitle("Sudoku") # rename needed
        self.showFullScreen()

        # --- Load board ---
        self.board_background = QLabel(self)
        self.original_pixmap = QPixmap("assets/board_9.png")

        self.update_board_geometry()

        self.showFullScreen()

    def update_board_geometry(self):
  
        if not hasattr(self, "original_pixmap"):
         return  # not done yet

        window_w = self.width()
        window_h = self.height()

        board_size = int(min(window_w, window_h) * 0.8)

        scaled = self.original_pixmap.scaled(
            board_size, board_size, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        self.board_background.setPixmap(scaled)

        margin_left = int(window_w * 0.03)   # 3% left
        margin_bottom = int(window_h * 0.05) # 5% down

        x = margin_left
        y = window_h - board_size - margin_bottom
        self.board_background.setGeometry(x, y, board_size, board_size)

        self.cell_size = board_size / 9
        self.board_background.show()


    def resizeEvent(self, event):
        """Automatyczne skalowanie przy zmianie rozmiaru"""
        self.update_board_geometry()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_F11:
            if self.isFullScreen():
                self.showNormal()
                self.setGeometry(100, 100, 1280, 720)
            else:
                self.showFullScreen()

        elif event.key() == Qt.Key_Escape and self.isFullScreen():
            self.showNormal()
            self.setGeometry(100, 100, 1280, 720)

    def mousePressEvent(self, event):
        x, y = event.x(), event.y()

        # board coordinates
        bx, by, bw, bh = self.board_background.geometry().getRect()
        if bx <= x <= bx + bw and by <= y <= by + bh:
            col = int((x - bx) // self.cell_size)
            row = int((y - by) // self.cell_size)
            print(f"Kliknięto pole: rząd {row}, kolumna {col}")
        else:
            print("Kliknięto poza planszą.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SudokuApp()
    sys.exit(app.exec_())
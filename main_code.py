from PyQt5.QtWidgets import QApplication, QMainWindow
from frontend import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # connect button
        self.ui.btn_gen1.clicked.connect(self.on_click1)
    
    def on_click1(self):
        X0 = float(self.ui.X0_1.toPlainText())
        print(X0)
        self.ui.gen1.setText("button clicked")
        

if __name__ == "__main__":
    app = QApplication([])

    window = MainWindow()
    window.show()

    app.exec_()
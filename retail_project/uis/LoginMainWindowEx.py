from PyQt6.QtWidgets import QMessageBox

from retail_project.connectors.employee_connector import EmployeeConnector
from retail_project.uis.Login import Ui_MainWindow


class LoginMainWindowEx(Ui_MainWindow):
    def __init__(self):
        super().__init__()

    def setupUi(self, MainWindow):
        super().setupUi(MainWindow)
        self.MainWindow = MainWindow
        self.setupSignalAndSlot()

    def showWindow(self):
        self.MainWindow.show()

    def setupSignalAndSlot(self):
        self.pushButtonLogin.clicked.connect(self.process_login)

    def process_login(self):
        email = self.lineEditEmail.text()
        pwd = self.lineEditPassword.text()

        ec = EmployeeConnector()
        ec.connect()
        em = ec.login(email, pwd)

        if em is None:
            msg = QMessageBox()
            msg.setText("Đăng nhập thất bại")
            msg.setWindowTitle("Không đăng nhập được")
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)
        else:
            msg = QMessageBox()
            msg.setText("Đăng nhập thành công")  # Sửa lỗi chính tả
            msg.setWindowTitle("Đăng nhập được")
            msg.setStandardButtons(QMessageBox.StandardButton.Ok)

        msg.exec()
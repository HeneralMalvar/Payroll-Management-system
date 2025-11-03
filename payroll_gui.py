from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QListWidget, QListWidgetItem,
    QFrame, QSizePolicy, QMainWindow
)
from PyQt6.QtCore import Qt
import sys


class PayrollSystem(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Payroll & Management System")
        self.setGeometry(0,0,1360,700)

        #--Root Layout (Horizontal: Sidebar + Main layout)
        root_layout = QHBoxLayout(self)
        root_layout.setSpacing(0)
        root_layout.setContentsMargins(0,0,0,0)
        self.setLayout(root_layout)


        #--Sidebar
        sidebar = QFrame()
        sidebar.setStyleSheet(
            "background-color: #26b4bc;"
        )
        sidebar.setFixedWidth(200)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0,0,0,0)
        sidebar_layout.setSpacing(0)

        #--Sidebar Tittle
        sidebar_title = QLabel("Company Payroll System")
        sidebar_title.setWordWrap(True)
        sidebar_title.setStyleSheet(
            "color: white; font-size: 18px; font-weight: bold; background-color: #125357; padding: 10px; "
        )
        sidebar_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(sidebar_title)

        #--Navigation Buttons

        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_employees = QPushButton("Employees")
        self.btn_payslips = QPushButton("Payslips")
        self.btn_reports = QPushButton("Reports")
        self.btn_auditing = QPushButton("Auditing")
        self.btn_allowance = QPushButton("Allowances")
        self.btn_deduction = QPushButton("Deductions")
        self.btn_settings = QPushButton("Settings")
        self.btn_messages = QPushButton("Messages")

        for btn in [self.btn_dashboard,self.btn_employees,self.btn_payslips,self.btn_reports,self.btn_auditing,self.btn_allowance,self.btn_deduction,self.btn_settings,
                    self.btn_messages]:
            btn.setStyleSheet(
              """
              QPushButton{
              text-align: left;
              padding: 10px 20px;
              border: none;
              color: white;
              background-color: transparent;
              font-size: 15px;
              
              }
              QPushButton:hover{
              background-color: #3c587c;
              }
              """
            )
            sidebar_layout.addWidget(btn)
        sidebar_layout.addStretch()

        #--Main Panel
        main_panel = QFrame()
        main_panel.setStyleSheet(
            "background-color: #d4d7d7;"
        )
        main_panel_layout = QVBoxLayout(main_panel)
        main_panel_layout.setContentsMargins(0,0,0,0)
        main_panel_layout.setSpacing(0)

        #Add sidebar
        root_layout.addWidget(sidebar)
        root_layout.addWidget(main_panel)





if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PayrollSystem()
    window.show()
    sys.exit(app.exec())





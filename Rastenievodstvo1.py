import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem

class MyProject(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    def initUI(self):
        self.setWindowTitle("Баланс продукции растениеводства")
        self.setGeometry(0, 0, 600, 600)
        self.l1 = QVBoxLayout(self)
        self.setLayout(self.l1)

        self.label0 = QLabel("Баланс продукции растениеводства")
        self.l1.addWidget(self.label0)

        self.label1 = QLabel('Урожайность, ц/га')
        self.l1.addWidget(self.label1)

        self.lineedit1 = QLineEdit(self)
        self.l1.addWidget(self.lineedit1)

        self.label2 = QLabel('Площадь посева')
        self.l1.addWidget(self.label2)

        self.lineedit2 = QLineEdit(self)
        self.l1.addWidget(self.lineedit2)

        self.b1 = QPushButton(self)
        self.b1.setText("Объем производства, ц")
        self.b1.clicked.connect(self.raschet1)
        self.l1.addWidget(self.b1)

        self.lineedit3 = QLineEdit(self)
        self.l1.addWidget(self.lineedit3)

        self.label3 = QLabel('Объем приобретения, ц')
        self.l1.addWidget(self.label3)

        self.lineedit4 = QLineEdit(self)
        self.l1.addWidget(self.lineedit4)

        self.label4 = QLabel('Объем реализации работникам, ц')
        self.l1.addWidget(self.label4)

        self.lineedit5 = QLineEdit(self)
        self.l1.addWidget(self.lineedit5)

        self.label5 = QLabel('Объем реализации сторонним организациям, ц')
        self.l1.addWidget(self.label5)

        self.lineedit6 = QLineEdit(self)
        self.l1.addWidget(self.lineedit6)

        self.b2 = QPushButton(self)
        self.b2.setText("Общий объем реализации, ц")
        self.b2.clicked.connect(self.raschet2)
        self.l1.addWidget(self.b2)

        self.lineedit7 = QLineEdit(self)
        self.l1.addWidget(self.lineedit7)

        self.label6 = QLabel('На семена, ц')
        self.l1.addWidget(self.label6)

        self.lineedit8 = QLineEdit(self)
        self.l1.addWidget(self.lineedit8)

        self.b3 = QPushButton(self)
        self.b3.setText("Баланс продукции")
        self.b3.clicked.connect(self.raschet3)
        self.l1.addWidget(self.b3)

        self.table = QTableWidget(self)
        self.table.setColumnCount(2)
        self.table.setRowCount(5)
        self.table.setHorizontalHeaderLabels(["Доходная часть", "Расходная часть"])
        self.table.setVerticalHeaderLabels(["Остаток на начало периода", "Произведено", "Приобретено", "Реализация", "На семена"])
        self.l1.addWidget(self.table)

    def raschet1(self):
            u = int(self.lineedit1.text())
            s = int(self.lineedit2.text())
            pr = u * s
            self.lineedit3.setText(str(pr))

    def raschet2(self):
            r1 = int(self.lineedit5.text())
            r2 = int(self.lineedit6.text())
            sr = r1 + r2
            self.lineedit7.setText(str(sr))

    def raschet3(self):
            ost = 2000
            pr = int(self.lineedit3.text())
            prich = int(self.lineedit4.text())
            real = int(self.lineedit7.text())
            sem = int(self.lineedit8.text())
            
            self.table.setItem(0, 0, QTableWidgetItem(str(ost)))
            self.table.setItem(1, 0, QTableWidgetItem(str(pr)))
            self.table.setItem(2, 0, QTableWidgetItem(str(prich)))
            self.table.setItem(3, 1, QTableWidgetItem(str(real)))
            self.table.setItem(4, 1, QTableWidgetItem(str(sem)))

app = QApplication(sys.argv)
wind = MyProject()
wind.show()
sys.exit(app.exec_())
from PyQt5.QtWidgets import (
    QApplication,
    QMessageBox,
    QPushButton,
    QLineEdit,
    QWidget,
    QFormLayout,
)
import sys
import json


class Talaba(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Talaba qo'shish ilovasi")
        self.setGeometry(200, 200, 450, 350)

        layout = QFormLayout()

        self.name_input = QLineEdit()
        self.surname_input = QLineEdit()
        self.age_input = QLineEdit()
        self.group_input = QLineEdit()
        self.save_button = QPushButton("Saqlash")
        self.save_button.clicked.connect(self.saqla)

        layout.addRow("Ism: ", self.name_input)
        layout.addRow("Familiya: ", self.surname_input)
        layout.addRow("Yosh: ", self.age_input)
        layout.addRow("Guruh: ", self.group_input)
        layout.addRow(self.save_button)

        self.setLayout(layout)

    def valid_ism(self):
        ism = self.name_input.text().strip()
        if not ism or not ism.isalpha():
            QMessageBox.critical(self, "Diqqat!", "Ism ni togri formatda kiriting!")
            return False
        return True

    def valid_fam(self):
        fam = self.surname_input.text().strip()
        if not fam or not fam.isalpha():
            QMessageBox.critical(self, "Diqqat!", "Familiyani togri formatda kiriting!")
            return False
        return True

    def valid_age(self):
        age = self.age_input.text().strip()
        try:
            age = int(age)
        except ValueError:
            QMessageBox.critical(self, "ValueError", "Age son bo'lishi kerak!")
            return False

        if age < 16 or age > 60:
            QMessageBox.critical(self, "Error", "Age 16-60 orasida  boladi!")
            return False
        return True

    def valid_guruh(self):
        guruh = self.group_input.text().strip()
        if not guruh:
            QMessageBox.critical(self, "Error", "Guruhni to'ldiring!")
            return False
        return True

    def saqla(self):
        if (
            self.valid_ism()
            and self.valid_fam()
            and self.valid_age()
            and self.valid_guruh()
        ):
            ism = self.name_input.text().strip()
            fam = self.surname_input.text().strip()
            age = int(self.age_input.text().strip())
            guruh = self.group_input.text().strip()

            data = {"name": ism, "surname": fam, "age": age, "group": guruh}

            try:
                with open("students.json", "r", encoding="utf-8") as f:
                    baza = json.load(f)
            except FileNotFoundError:
                baza = []
            baza.append(data)
            with open("students.json", "w", encoding="utf-8") as file:
                json.dump(baza, file, indent=4)
            QMessageBox.information(self, "Information", "Muvaffaqiyatli qo'shildi")
            self.name_input.clear()
            self.surname_input.clear()
            self.age_input.clear()
            self.group_input.clear()


app = QApplication(sys.argv)
window = Talaba()
window.show()
sys.exit(app.exec_())

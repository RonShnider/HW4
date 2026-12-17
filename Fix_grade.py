import os
import sys
import subprocess 


from Pyside6.QtWidgets import ( QApplication , QMainWindow , QWidget , QVBoxLayout , QHBoxLayout ,QPushButton , QLabel , QSpinBox , QTableWidgetItem , QFileDialog) 

from About import AboutWindow

class GradeFixerWindow (QMainWindow) :
    def __init__(self):
        super().__init__()

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = ''

        self.csv_title_row = ''
        self.credits_window = AboutWindow()
        self.initUI()
        

    




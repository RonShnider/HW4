import os
import sys
import subprocess 


from PySide6.QtWidgets import ( QApplication , QMainWindow , QWidget , QVBoxLayout , QHBoxLayout ,QPushButton , QLabel , QSpinBox , QTableWidgetItem , QFileDialog , QTableWidget) 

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
    def initUI(self):
        self.setWindowTitle("Grades corrector")
        self.setGeometry(100,100,560,720)

        self.heading_text = QLabel("Grades corrector") 
        self.heading_text.setObjectName("heading text") 

        self.pick_csv_btn = QPushButton("Choose Grades File")
        self.pick_csv_btn.clicked.connect(self.pick_csv)

        self.points_caption = QLabel("Bonus points - type number and press enter : ")

        self.extra_points_box = QSpinBox()
        self.extra_points_box.setRange(0, 100)
        self.extra_points_box.setSuffix("points")
        self.extra_points_box.editingFinished.connect(self.add_extra_points)
        self.scores_grid = QTableWidget(50, 3)
        self.scores_grid.setHorizontalHeaderLabels( ["ID" , "Original Grades" , "Corrected Grades"] )             
        

    




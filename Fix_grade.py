import os
import sys
import subprocess 


from PySide6.QtWidgets import ( QApplication , QMainWindow , QWidget , QVBoxLayout , QHBoxLayout ,QPushButton , QLabel , QSpinBox , QTableWidgetItem , QFileDialog , QTableWidget) 
from PySide6.QtCore import Qt 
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
        self.heading_text.setObjectName("heading_text") 
        self.heading_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.pick_csv_btn = QPushButton("Choose Grades File")
        self.pick_csv_btn.clicked.connect(self.pick_csv)

        self.points_caption = QLabel("Bonus points - type number and press enter : ")

        self.extra_points_box = QSpinBox()
        self.extra_points_box.setRange(0, 100)
        self.extra_points_box.setSuffix("points")
        self.extra_points_box.editingFinished.connect(self.add_extra_points)
        self.scores_grid = QTableWidget(50, 3)
        self.scores_grid.setHorizontalHeaderLabels( ["ID" , "Original Grades" , "Corrected Grades"] )     

        self.scores_grid.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.scores_grid.setColumnWidth(0, 160)
        self.scores_grid.setColumnWidth(1, 160)
        self.scores_grid.horizontalHeader().setStretchLastSection(True)

        self.save_changes_btn = QPushButton("Update File")
        self.save_changes_btn.setObjectName("save_changes_btn")
        self.save_changes_btn.clicked.connect(self.save_changes)

        self.info_btn = QPushButton("About")
        self.info_btn.clicked.connect(self.show_info)

        self.feedback_text = QLabel("No file loaded yet")
        self.feedback_text.setObjectName("feedback_text")


        points_row = QHBoxLayout()
        points_row.addWidget(self.points_caption)
        points_row.addWidget(self.extra_points_box)
        points_row.addStretch()

        bottom_row = QHBoxLayout()
        bottom_row.addWidget(self.save_changes_btn)
        bottom_row.addWidget(self.info_btn)
        main_column = QVBoxLayout()
        main_column.addWidget(self.heading_text)
        main_column.addWidget(self.pick_csv_btn)
        main_column.addLayout(points_row)
        
        main_column.addWidget(self.scores_grid)
        main_column.addLayout(bottom_row)
        main_column.addWidget(self.feedback_text)

        holder = QWidget()
        holder.setLayout(main_column)
        self.setCentralWidget(holder)

    def pick_csv(self):
            chosen_path, _ = QFileDialog.getOpenFileName(self, "Choose a grades file")
            if chosen_path == '':
                return

            self.selected_file = chosen_path

            self.student_ids.clear()
            self.original_grades.clear()
            self.corrected_grades.clear()

            with open(self.selected_file, 'r') as f:
                self.csv_title_row = f.readline().strip()
                for line in f:
                    if line.strip() != '':
                        sid, mark = line.strip().split(',')
                        self.student_ids.append(sid)
                        self.original_grades.append(float(mark))
                        self.corrected_grades.append(float(mark))


            self.extra_points_box.setValue(0)
            self.refresh_scores_grid()
            self.feedback_text.setText(f"Loaded {len(self.student_ids)} students")


    def refresh_scores_grid(self):
        self.scores_grid.clearContents()
        for row in range(len(self.student_ids)):
            self.scores_grid.setItem(row, 0, QTableWidgetItem(self.student_ids[row]))
            self.scores_grid.setItem(row, 1, QTableWidgetItem(str(self.original_grades[row])))
            self.scores_grid.setItem(row, 2, QTableWidgetItem(str(self.corrected_grades[row])))


    def add_extra_points(self):
        if self.selected_file == '':
            self.feedback_text.setText("Please choose a grades file first")
            return

        bonus = self.extra_points_box.value()
        for i in range(len(self.original_grades)):
            fixed = self.original_grades[i] + bonus
            if fixed > 100:
                fixed = 100.0
            self.corrected_grades[i] = fixed

        self.refresh_scores_grid()
        self.feedback_text.setText(f"Added {bonus} points (max grade is 100)")

         
    def save_changes(self):
        if self.selected_file == '':
            self.feedback_text.setText("Please choose a grades file first")
            return

        with open(self.selected_file, 'w') as f:
            f.write(self.csv_title_row + "\n")
            for i in range(len(self.student_ids)):
                f.write(f"{self.student_ids[i]},{self.corrected_grades[i]}\n")

        self.feedback_text.setText("File updated")
        self.launch_in_excel()


    def launch_in_excel(self):
        if sys.platform == "win32":
            os.startfile(self.selected_file)
        elif sys.platform == "darwin":
            subprocess.call(["open", self.selected_file])
        else:
            subprocess.call(["xdg-open", self.selected_file])


    def show_info(self):
        self.credits_window.show()

    

if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = GradeFixerWindow()
    window.show()
    app.exec()



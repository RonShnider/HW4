
import numpy as np

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                               QPushButton, QLabel, QFileDialog)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PySide6.QtCore import Qt
from About import AboutWindow



class SalesPlotWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.temps_list = []
        self.income_list = []
        self.csv_path = ''

        self.credits_window = AboutWindow()
        self.initUI()
        self.plot_sales()


    
    def initUI(self):
        self.setWindowTitle("Ice Cream Sales")
        self.setGeometry(100, 100, 820, 640)

        self.heading_text = QLabel("Ice Cream Truck Sales vs. Temperature")
        self.heading_text.setObjectName("heading_text")
        self.heading_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.load_sales_btn = QPushButton("Choose Sales File")
        self.load_sales_btn.clicked.connect(self.load_sales_file)

        self.info_btn = QPushButton("About")
        self.info_btn.clicked.connect(self.show_info)

        top_row = QHBoxLayout()
        top_row.addWidget(self.load_sales_btn)
        top_row.addWidget(self.info_btn)

        self.plot_figure = Figure()
        self.plot_canvas = FigureCanvasQTAgg(self.plot_figure)
        self.plot_canvas.setMinimumSize(500, 400)
        self.plot_ax = self.plot_figure.add_subplot()

        self.plot_tools = NavigationToolbar2QT(self.plot_canvas, self)
        self.plot_tools.hide()
        self.plot_tools.zoom()

        self.reset_view_btn = QPushButton("Reset Zoom")
        self.reset_view_btn.setObjectName("small_btn")
        self.reset_view_btn.clicked.connect(self.plot_tools.home)

        self.export_png_btn = QPushButton("Save Graph")
        self.export_png_btn.setObjectName("small_btn")
        self.export_png_btn.clicked.connect(self.plot_tools.save_figure)

        graph_row = QHBoxLayout()
        graph_row.addStretch()
        graph_row.addWidget(self.reset_view_btn)
        graph_row.addWidget(self.export_png_btn)
        graph_row.addStretch()

        self.feedback_text = QLabel("No file loaded yet. Drag a rectangle on the graph to zoom in.")
        self.feedback_text.setObjectName("feedback_text")

        main_column = QVBoxLayout()
        main_column.addWidget(self.heading_text)
        main_column.addLayout(top_row)
        main_column.addWidget(self.plot_canvas)
        main_column.addLayout(graph_row)
        main_column.addWidget(self.feedback_text)

        holder = QWidget()
        holder.setLayout(main_column)
        self.setCentralWidget(holder)




    def load_sales_file(self):
        chosen_path, _ = QFileDialog.getOpenFileName(self, "Choose a sales file")
        if chosen_path == '':
            return

        self.csv_path = chosen_path
        self.temps_list.clear()
        self.income_list.clear()

        with open(self.csv_path, 'r') as f:
            next(f)  # skip the header line
            for line in f:
                if line.strip() != '':
                    t, r = line.strip().split(',')
                    self.temps_list.append(float(t))
                    self.income_list.append(float(r))

        self.feedback_text.setText(f"Loaded {len(self.temps_list)} days of sales")
        self.plot_sales()




    def plot_sales(self):
        self.plot_ax.clear()

        self.plot_ax.spines["top"].set_visible(False)
        self.plot_ax.spines["right"].set_visible(False)
        self.plot_ax.set_title("Revenue vs. Temperature", fontweight="bold")
        self.plot_ax.set_xlabel("Outdoor Temperature (°C)")
        self.plot_ax.set_ylabel("Revenue ($)")

        if len(self.temps_list) > 0:
            self.plot_ax.scatter(self.temps_list, self.income_list, s=1,
                                 color="#1d4ed8", label="Daily sales")

            
            slope, intercept = np.polyfit(self.temps_list, self.income_list, 1)
            trend_x = np.linspace(min(self.temps_list), max(self.temps_list), 100)
            trend_y = np.polyval([slope, intercept], trend_x)
            self.plot_ax.plot(trend_x, trend_y, color="red", label="Trend line")

            self.plot_ax.text(0.03, 0.88, f"y = {slope:.2f}x {intercept:+.2f}",
                              transform=self.plot_ax.transAxes, fontsize=12, color="red")
            self.plot_ax.legend(loc="lower right")

        self.plot_figure.tight_layout()
        self.plot_canvas.draw()
        self.plot_tools.update()  


    def show_info(self):
        self.credits_window.show()


if __name__ == "__main__":
    app = QApplication()

    with open("style.qss") as f:
        app.setStyleSheet(f.read())

    window = SalesPlotWindow()
    window.show()
    app.exec()
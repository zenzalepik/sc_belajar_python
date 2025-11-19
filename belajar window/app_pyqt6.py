import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Aplikasi Desktop PyQt6")
        self.setGeometry(100, 100, 400, 300)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Widgets
        self.label = QLabel("Selamat datang di aplikasi PyQt6!")
        layout.addWidget(self.label)
        
        self.entry = QLineEdit()
        self.entry.setPlaceholderText("Masukkan teks di sini")
        layout.addWidget(self.entry)
        
        self.button = QPushButton("Klik Saya")
        self.button.clicked.connect(self.button_click)
        layout.addWidget(self.button)
        
        self.output_label = QLabel("")
        layout.addWidget(self.output_label)
    
    def button_click(self):
        text = self.entry.text()
        if text:
            self.output_label.setText(f"Anda mengetik: {text}")
        else:
            self.output_label.setText("Silakan masukkan teks terlebih dahulu")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
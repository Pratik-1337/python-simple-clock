import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QGraphicsBlurEffect, QGraphicsDropShadowEffect
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QFontDatabase, QPixmap, QColor

class Clock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.bg_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Simple Clock")
        self.setGeometry(525, 315, 800, 600)
        self.setFixedSize(self.width(), self.height())

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet("""font-size: 130px;
                                      border-radius: 5px;
                                      color: white;""")
        
        self.time_label.raise_()

        #Shadow Effect for Clock Text
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setXOffset(2)
        shadow.setYOffset(2)
        shadow.setColor(QColor(0, 0, 0, 200))
        self.time_label.setGraphicsEffect(shadow)

        #Background Image
        pix = QPixmap("background_image.png")
        self.bg_label.setPixmap(pix)
        self.bg_label.setScaledContents(True)
        self.bg_label.setGeometry(0, 0, self.width(), self.height())


        #Background Image Blur
        blur = QGraphicsBlurEffect()
        blur.setBlurRadius(5)
        self.bg_label.setGraphicsEffect(blur)

        #Font
        font_id = QFontDatabase.addApplicationFont("Minecraft.ttf")
        families = QFontDatabase.applicationFontFamilies(font_id)
        self.time_label.setFont(QFont(families[0], 80))

        #Update Time every Second
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)


if __name__=="__main__":
    app = QApplication(sys.argv)
    clock = Clock()
    clock.show()
    sys.exit(app.exec_())
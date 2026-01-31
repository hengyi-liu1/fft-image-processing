import sys

from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout

from PyQt5.QtGui import QImage, QPixmap

from BmpReader import read_bmp
import ImageResizer
import DFT
from FFT_m import fft_mag_spectrum as fft_mag_spectrum_old
from FFT import fft_mag_spectrum as fft_mag_spectrum
import BmpWriter


class ImageViewer(QWidget):

    buffer = bytearray(0)
    width = 0
    height = 0

    def __init__(self):

        super().__init__()

        self.setWindowTitle("My Image Viewer")

        self.resize(800, 600)

 

        layout = QVBoxLayout()

        self.image_label = QLabel("Show image here")

        self.image_label.setScaledContents(True)

        layout.addWidget(self.image_label)

 

        self.setLayout(layout)

 

        # self.display_image()

    def setBuffer(self, buffer):
        self.buffer = buffer
    
    def setWidth(self, width):
        self.width = width
    
    def setHeight(self, height):
        self.height = height

    def display_image(self):
        # height, width = 100, 100
        # buffer = bytearray(width * height * 3)  # Creates a buffer
        # r = 0
        # while r < height:
        #     c = 0
        #     while c < width:
        #         pos = (r * width + c) * 3
        #         buffer[pos] = 255
        #         buffer[pos + 1] = 0
        #         buffer[pos + 2] = 0
        #         c = c + 1
        #     r = r + 1

        qimage = QImage(self.buffer, self.width, self.height, 3 * self.width, QImage.Format_RGB888)

 

        # Display image

        pixmap = QPixmap.fromImage(qimage)

        self.image_label.setPixmap(pixmap)



if __name__ == "__main__":

    app = QApplication(sys.argv)

    viewer = ImageViewer()

    image_data = read_bmp("./images/Mona-Lisa.bmp")
    buffer = image_data.pixel_data
    width = 16
    height = 16

    buffer = ImageResizer.resizeImage(image_data.pixel_data, image_data.width, image_data.height, width, height)
    # buffer = DFT.pad_grayscale(fft_mag_spectrum_old(DFT.grayscale(buffer, width, height), width, height), width, height)
    buffer = DFT.pad_grayscale(fft_mag_spectrum(DFT.grayscale(buffer, width, height), width, height), width, height)


    # BmpWriter.writeBmp("./fft-results/mona-lisa-256-256-fast.bmp", buffer, width, height)

    viewer.setBuffer(buffer)
    viewer.setWidth(width)
    viewer.setHeight(height)

    # viewer.display_image()
    viewer.show()

    sys.exit(app.exec_())

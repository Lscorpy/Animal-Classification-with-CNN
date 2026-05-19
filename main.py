import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel,QDialog, QPushButton, QFileDialog, QVBoxLayout,QMessageBox,QDesktopWidget
from PyQt5.QtGui import QFont,QPixmap
from PyQt5.QtCore import Qt
import tensorflow as tf
import numpy as np
import cv2
import os

# URL
# https://www.tutorialspoint.com/pyqt5/pyqt5_drawing_api.htm
# https://www.pythonguis.com/tutorials/creating-your-first-pyqt-window/

kerasfile='animal_classification_model.keras'
path=os.path.dirname(os.path.realpath(__file__))
loaded_model = tf.keras.models.load_model(os.path.join(path,kerasfile))

class TakeImageWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUser_Interface()
        self.file_name=str()

    def initUser_Interface(self):

        # Set up the layout
        vbox_layout = QVBoxLayout()

        # Print the instruction for the user 
        self.lbl = QLabel(" Insturction:\n Choose the image that needed to classified, and click the 'Classify' Button\n"+
                          ' \n Remark:\n Our image classification model only be able to classified the animal of the following\n'+
                          ' classes (cat, cow, dog, elephant, gorilla, horse, orangutan, parrot, rabbit, sheep)\n', self)
        self.lbl.setFont(QFont('Times New Roman', 10))
        self.lbl.setAlignment(Qt.AlignLeft)
        self.lbl.adjustSize()
        self.lbl.setWordWrap(True)
        vbox_layout.addWidget(self.lbl)
           
        self.lbl2 = QLabel('Image Chosen:', self)
        self.lbl2.setFont(QFont('Times New Roman', 13))
        self.lbl2.move(3, 130)
        self.lbl2.adjustSize()
        vbox_layout.addWidget(self.lbl2)

        self.lbl3 = QLabel('No Selected Image', self)
        self.lbl3.setFont(QFont('Times New Roman', 13))
        self.lbl3.move(210,320)
        self.lbl3.adjustSize()
        vbox_layout.addWidget(self.lbl3)

       # Create two button for open image and classify
        self.button1 = QPushButton('Open Image', self)
        self.button1.setFixedSize(150, 50)  
        self.button1.setStyleSheet("font-size: 16px;")  # Set the size of the text
        self.button1.move(110, 620)
        vbox_layout.addWidget(self.button1)

        self.button2 = QPushButton('Classify', self)
        self.button2.setFixedSize(150, 50)  
        self.button2.setStyleSheet("font-size: 16px;")  # Set the size of the text
        self.button2.move(310, 620)
        vbox_layout.addWidget(self.button2)

        self.button1.clicked.connect(self.openImage)
        self.button2.clicked.connect(self.window2)

        # To display the choosed image
        self.image_label = QLabel(self)
        self.image_label.move(60,170)
        vbox_layout.addWidget(self.image_label)
        self.setLayout(vbox_layout)

        self.resize(585,700)
        self.center()
        self.setWindowTitle('Image Classification')
        self.show()

    def openImage(self):
        # Open a file dialog to select an image
        options = QFileDialog.Options()
        self.file_name, _ = QFileDialog.getOpenFileName(self, 'Open Image File', '', 'Images (*.png *.jpg *.jpeg *.bmp)', options=options)
        print(self.file_name)
        if(self.file_name):
            pixmap = QPixmap(self.file_name)
            resized_pixmap = pixmap.scaled(480, 400)
            self.image_label.setPixmap(resized_pixmap)
            self.image_label.adjustSize()
    

    def closeEvent(self, event):
        reply = QMessageBox.question(self, 'Quit this window',
                                    "Are you sure to quit?", QMessageBox.Yes | 
                                        QMessageBox.No, QMessageBox.No)

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


    def center(self):
        mainwindow_located = self.frameGeometry()
        central_position = QDesktopWidget().availableGeometry().center()
        mainwindow_located.moveCenter(central_position)
        self.move(mainwindow_located.topLeft())
    
    def window2(self):
        if self.file_name:
            self.dialog = Classification_window(self.file_name,self)
            self.dialog.show()
        else:
            error=error_window(self)
            error.show()

# subwindow to do classification and display the result
class Classification_window(QDialog):
    def __init__(self,image_path, parent=None):
        super().__init__(parent)
        self.__result=self.CNNmodel(image_path)
        self.image_path=image_path
        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()
        self.lbl = QLabel(self.__result, self)
        self.lbl.setFont(QFont('Times New Roman', 30))
        self.lbl.move(20, 20)

        vbox.addWidget(self.lbl)
        self.setLayout(vbox)          

        self.resize(250,180)
        self.center()
        self.setWindowTitle('Classification Result')
        self.show()

    def center(self):
        mainwindow_located = self.frameGeometry()
        central_position = QDesktopWidget().availableGeometry().center()
        mainwindow_located.moveCenter(central_position)
        self.move(mainwindow_located.topLeft())
    
    def CNNmodel(self,image_path):
        label_class=['Cat', 'Cow', 'Dog', 'Elephant', 'Gorilla',
                      'Horse', 'Orangutan', 'Parrot', 'Rabbit', 'Sheep']
        img=cv2.imread(image_path)
        resize=tf.image.resize(img,(256,256))
        yy =loaded_model.predict(np.expand_dims(resize/255,0))
        print(label_class,yy,sep='\n')
        x=np.argmax(yy)
        return (f"The image represents a {label_class[x]}")

#subwindow for print the error message 
class error_window(QDialog):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        vbox = QVBoxLayout()
        self.lbl = QLabel('You have not chosen any image!!!', self)
        self.lbl.setFont(QFont('Times New Roman', 30))
        self.lbl.move(20, 20)

        vbox.addWidget(self.lbl)
        self.setLayout(vbox)          

        self.resize(250,180)
        self.center()
        self.setWindowTitle('ERROR')
        self.show()

    def center(self):
        mainwindow_located = self.frameGeometry()
        central_position = QDesktopWidget().availableGeometry().center()
        mainwindow_located.moveCenter(central_position)
        self.move(mainwindow_located.topLeft())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TakeImageWindow()
    sys.exit(app.exec_())

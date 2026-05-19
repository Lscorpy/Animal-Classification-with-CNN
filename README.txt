Animal Image Classification by CNN Model
I. Introduction 
This program is an animal image classification tool that utilizes a Convolutional Neural Network (CNN) model to classify images of animals. The application is built using Python and the PyQt5 library for the graphical user interface (GUI). The CNN model is pre-trained to recognize ten different animal classes: cat, cow, dog, elephant, gorilla, horse, orangutan, parrot, rabbit, and sheep.


II. Software Requirements：
- Python 3.0 or newer version
- PyQt5 library
- TensorFlow library
- OpenCV library
- NumPy library
- Matplotlib library
- Pre-trained CNN Model (Included in the zip file with filename "animal_classification_model.keras")

*** Ensure you have the required packages installed before running the program. 

A. Installation Guide Of Required Libraries Via PIP
- For Jupyter Notebook:
{
	!pip install PyQt5
	!pip install tensorflow
	!pip install openCV
	!pip install numpy
	!pip install matplolib
}

- For other platforms (e.g. Visual Studio Code):
First open the command prompt, copy the command below into command prompt and hit the 'Enter' key.
{	pip install PyQt5 tensorflow opencv-python numpy matplotlib	}

B. Pre-trained CNN Model To Be Downloaded
Additionally, a pre-trained CNN model file with the filename "animal_classification_model.keras" is required. This pre-trained CNN model file is included in this zip file. 

*** Ensure that the pre-trained model "animal_classification_model.keras" is in the same directory as the main program script "main.py".


III. Program Restriction:
The image file type that can be used in the classification process depends on OpenCV, typically including JPEG,JPG,PNG, etc.


IV. Program Usage
1. Start The Program By Running The Script Via Python
	Open command prompt and paste the command below into command prompt and hit the 'Enter' key.
	python "(path of main.py)

2. Appearance Of User Interface
	The main window of the application will open with instructions on how to use the program.

3. Select An Image
	Click the Open Image button to open a file dialog and select an image file. The supported image formats are PNG, JPG, JPEG, BMP and etc. Once an image is selected, it will be displayed in the main window.

4. Classify The Selected Image
	Click on the 'Classify' button to classify the selected image. A new window will appear displaying the classification result, which will indicate which animal class the image belongs to.

5. The user can repeat the process to classify other images or close the program when done.


V. Program Structure
1. Main Window Creation
	The program uses QMainWindow to create the primary window for the application.

2. UI Components 
	It employs various PyQt5 components such as QLabel, QDialog, QPushButton, QVBoxLayout, QMessageBox, and QDesktopWidget to display text, images, and buttons at appropriate locations, enabling users to interact with the application.

3. Image Selection
	QFileDialog is used to allow users to browse their file system and select an image file for classification.

4. Model Loading 
	The pre-trained model is loaded using tf.keras.models.load_model('animal_classification_model.keras'), which is then used to classify the selected image.

5. Classification Result 
	A new window is created to display the classification result to the user after an image is classified.

6. Error Window 
	A dialog window class that displays an error message if no image is selected when attempting to classify.

VI. Exiting The Program
	Users can click the 'X' button at the top-right corner of the window to close and exit the application.


VII. Additional Notes
- The pre-trained CNN model is capable of classifying images into one of the ten specified animal classes. Ensure that the images you select are relevant to these classes for accurate results.
- The classification process may take a few seconds depending on the performance of your hardware.


VIII. Contact Information
For any issues or further assistance, please contact any of the following contacts via the respective email addresses.
- Lee Yuan Kai		: DSC2302024@xmu.edu.my
- Kong Kwok Wai		: DSC2304096@xmu.edu.my
- Lim Ing Xian, Jonas	: DSC2304405@xmu.edu.my

Thank you for using the Animal Image Classification program! We hope it serves your needs effectively.


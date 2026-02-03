import cv2
from tkinter import *
from tkinter import filedialog
def Convert(image):                 #Definition of the function
    #Reads the original image
    original_image = cv2.imread(root.filename)

    #Convert the image to grayscale
    Gray_image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    #Apply a Gaussian blur to the image
    Blur_image = cv2.GaussianBlur(Gray_image, (3, 3), 0)
    detect_edge = cv2.adaptiveThreshold(Blur_image, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 5, 5)

    # Apply the mask to the original image
    output = cv2.bitwise_and(image, image, mask=detect_edge)
    #shows the B/W effect on the output
    Gray_imagec = cv2.cvtColor(output, cv2.COLOR_RGB2GRAY)

    #Showing the image
    cv2.imshow("Original picture", original_image)
    cv2.imshow("Cartoon Effect", output)
    cv2.imshow("Black&White",Gray_imagec)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


#Creater_'kishan-pratap-singh'

#Shows the the dialog box and the image path
root=Tk()
root.filename=filedialog.askopenfilename(initialdir='/gui/images',title='SELECT A FILE',filetypes=(("jpg files","*.jpg"),('png files','*.png'),('jpeg files','*.jpeg')))
my_label=Label(root,text=root.filename).pack()

# Read the image
img = cv2.imread(root.filename)
Convert(img)
                                                           

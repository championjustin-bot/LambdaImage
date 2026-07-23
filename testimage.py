import cv2
import os

image = '2d.jpg'

img = cv2.imread(image)

shape = img.shape

print("Height is " + str(shape[0]) + " Width is "  + str(shape[1]) )
cv2.rectangle(img, (5, 5), (220, 220), (0, 255, 0), 2)

outputfile = 'justin.jpeg'

cv2.imwrite(outputfile,img)


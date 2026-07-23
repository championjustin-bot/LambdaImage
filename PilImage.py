#This code is based on the example which is provided at
#https://docs.aws.amazon.com/rekognition/latest/dg/images-displaying-bounding-boxes.html
#this example code has then been adapted to the scenario which is needed for Lambda
#Any questions please speak to Justin Champion jjc1@staffs.ac.uk

from PIL import Image, ImageDraw
import os
import json

imagename = "2d.jpg"
output_path = "Justin.jpg"

with open('output.json') as f:
    response = json.load(f)
    
#print(response)
image = Image.open(imagename)
imgWidth, imgHeight = image.size
draw = ImageDraw.Draw(image)

for label in response.get("Labels", []):
    # Check if the current label is the "Building" label
    if label.get("Name") == "Building":
        # If it is, iterate through its 'Instances' list
        for instance in label.get("Instances", []):
           bounding_box = instance.get("BoundingBox", {})
           print("Top is " + str(bounding_box["Top"]) + "\n")
           print("Width is " + str(bounding_box["Width"]) + "\n")
           print("Height is " + str(bounding_box["Height"]) + "\n")
           print("Left is " + str(bounding_box["Left"]) + "\n")
           Top = imgHeight *bounding_box["Top"]
           Width = imgWidth * bounding_box["Width"]
           Height = imgHeight *bounding_box["Height"]
           Left = imgWidth  * bounding_box["Left"]
           draw.rectangle((Left, Top, Left+Width, Top+Height), outline="yellow", width=3)
              
              

#draw.rectangle((50, 50, 150, 150), outline="yellow", width=3)

image.save(output_path)

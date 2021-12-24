## Krrish Gayash
## 7 years old
# Youngwonks CCI Fair 2021
## Name of project - "Social Distance Checker"

import cv2
import numpy as np
#text to speech conversion libary
import os
from playsound import playsound


# initialize the HOG descriptor/person detector
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())


#standard opencv camera capture
cap = cv2.VideoCapture("test_video.mp4")
#image is stored in frame
for k in range (1,3):
        ret, frame = cap.read()
while(True):
    ret, frame = cap.read()
    if (ret==False):
        break;
    width = int(frame.shape[1]/1)
    height = int(frame.shape[0]/1)
    dim = (width, height)
    frame = cv2.resize(frame,dim, interpolation = cv2.INTER_AREA)
    
    # detect people in the image
    # returns the bounding boxes for the detected objects
    boxes, weights = hog.detectMultiScale(frame, winStride=(8,8) )
    boxes = np.array([[x, y, x + w, y + h] for (x, y, w, h) in boxes])
    
        
    for (xA, yA, xB, yB) in boxes:
        # display the detected boxes in the colour picture
        cv2.rectangle(frame, (xA, yA), (xB, yB),
                          (0, 255, 0), 2)
    
    cv2.imshow('frame',frame)
    cv2.waitKey(1000)
    people_number=len(boxes)
    if people_number>=1:
        print("not safe to go out")
        playsound('str1.mp3')
    if people_number<1:
        print("safe to go outside")
        playsound('str2.mp3')


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


# -*- coding: utf-8 -*-
"""
Created on Fri Dec  9 17:11:13 2022

@author: Asus
"""

import cv2 as cv

#img = cv.imread("./images/cat.jpg")

#cv.imshow('cats',img)

capture = cv.VideoCapture("./Vision/dog.mp4")

while True:
    isTrue, frame = capture.read()
    
    cv.imshow('Video',frame)
    
    if cv.waitKey(20) & 0xFF==ord('d'):
        break
    
capture.release()
cv.destroyAllWindows()
    

#cv.waitKey(0)
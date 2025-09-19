# -*- coding: utf-8 -*-
"""
Created on Sun Dec 11 13:27:50 2022

@author: Asus
"""

import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3),dtype='uint8')

cv.imshow('blank',blank)

blank[:] = 0,0,255

cv.imshow('green',blank)

# draw a rectangle
cv.rectangle(blank,(0,0),(250,250),(0,255,0),thickness=-1)
cv.imshow("Rectangle",blank)

# draw  a circle
cv.circle(blank,(blank.shape[1]//2,blank.shape[0]//2),40,(255,0,0),thickness=-1)
cv.imshow("circle",blank)

# draw a line
cv.line(blank,(100,250),(300,500),(255,255,255),thickness = 3)
cv.imshow('line',blank)

# Write text on screen
cv.putText(blank,'Hello!! yoyo',(0,215),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,255,255),2)
cv.imshow("Text",blank)


cv.waitKey(0)
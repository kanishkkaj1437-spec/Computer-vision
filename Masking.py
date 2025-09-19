# -*- coding: utf-8 -*-
"""
Created on Wed Dec 14 19:28:47 2022

@author: Asus
"""

import cv2 as cv
import numpy as np

img = cv.imread('./images/cats.jpg')
cv.imshow('Cats',img)

blank = np.zeros(img.shape[:2], dtype ='uint8')
cv.imshow('Blanked Image',blank)


circle = cv.circle(blank.copy(), (img.shape[1]//2, img.shape[0]//2), 100, 255, -1)
#cv.imshow('Mask',mask)
rectangle = cv.rectangle(blank.copy(), (30,30), (370,370), 255, -1)

weird_image = cv.bitwise_and(rectangle,circle)
cv.imshow('Weird Image', weird_image)

masked = cv.bitwise_and(img,img,mask = weird_image)
cv.imshow('Masked',masked)


cv.waitKey(0)

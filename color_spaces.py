# -*- coding: utf-8 -*-
"""
Created on Tue Dec 13 13:44:24 2022

@author: Asus
"""

import cv2 as cv
#from matplotlib import pyplot as plt

img = cv.imread('./images/park.jpg')
cv.imshow('Park', img)

# BGR to GRAY
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray', gray)

# BGR to HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV',hsv)

# BGR to l*a+b (LAB)
lab = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow('Lab',lab)

#BGR to RGB
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('RGB',rgb)

#plt.imshow(rgb)
#plt.show()

lab_bgr = cv.cvtColor(lab, cv.COLOR_LAB2BGR)
cv.imshow('LAB --> BGR', lab_bgr)



cv.waitKey(0)

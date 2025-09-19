# -*- coding: utf-8 -*-
"""
Created on Tue Dec 13 20:38:41 2022

@author: Asus
"""

import cv2 as cv

img = cv.imread('./images/cats.jpg')
cv.imshow('CATS',img)

# Averaging Blur technique
average = cv.blur(img,(3,3))
cv.imshow('Averaging Blur', average)

# Gaussian Blur
gauss = cv.GaussianBlur(img,(3,3),0)
cv.imshow('Gaussian Blur',gauss)

# Median Blur
median = cv.medianBlur(img,3)
cv.imshow('Median',median)

# Bilateral Blurring --> Keeps the edges intact
bilateral = cv.bilateralFilter(img, 10, 25, 35)
cv.imshow('Bilateral',bilateral)



cv.waitKey(0)


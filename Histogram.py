# -*- coding: utf-8 -*-
"""
Created on Wed Dec 14 20:12:34 2022

@author: Asus
"""

import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img = cv.imread('./images/cats_2.jpg')
cv.imshow('Cats',img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

blank = np.zeros(img.shape[:2], dtype='uint8')

mask = cv.circle(blank, (img.shape[1]//2, img.shape[0]//2), 100, 255, -1)

masked = cv.bitwise_and(img,img, mask = mask)
cv.imshow('Mask', masked)



#gray_hist = cv.calcHist([gray], [0], None, [256], [0,256])
#gray_hist = cv.calcHist([gray], [0], mask, [256], [0,256])

#plt.figure()
#plt.title('GrayScale Histogam')
#plt.xlabel('Bins')
#plt.ylabel('no of pixels')
#plt.plot(gray_hist)
#plt.xlim([0,256])
#plt.show()

# Coloured histograms
plt.figure()
plt.title('coloured Histogam')
plt.xlabel('Bins')
plt.ylabel('no of pixels')
colors = ('b','g','r')
for i,col in enumerate(colors):
    hist = cv.calcHist([img], [i], mask, [256], [0,256]) # Mask will be entered instead of masked
    plt.plot(hist, color = col)
    plt.xlim([0,256])
    
plt.show()    
    


cv.waitKey(0)
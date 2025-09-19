# -*- coding: utf-8 -*-
"""
Created on Fri Dec 16 18:55:10 2022

@author: Asus
"""

import cv2 as cv

img = cv.imread('./images/group_2.jpg')
cv.imshow('Lady',img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Image', gray)

haar_cascade = cv.CascadeClassifier('haarcascade_frontalface_default.xml')

faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor = 1.1, minNeighbors = 3)

print(f'No of faces found = {len(faces_rect)}')
print(faces_rect)

for (x,y,w,h) in faces_rect :
    cv.rectangle(img, (x,y), (x+w,y+h), (0,255,0), thickness = 2)
    
cv.imshow('Detected Faces',img)    
    
    
    
    

cv.waitKey(0)
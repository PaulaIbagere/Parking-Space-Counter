import cv2 as cv
import pickle
import cvzone
import numpy as np

# video feed
cap = cv.VideoCapture("carPark.mp4")

with open('CarParkPos', 'rb') as f:
        posList = pickle.load(f)

width, height = 107, 48

def checkParkingSpace(imgPro):
    spaceCounter = 0
    for pos in posList:
        x,y = pos

        # To crop the images
        imgCrop = imgPro[y:y+height, x:x+width]
        # cv.imshow(str(x*y), imgCrop)
        # To count the non zero pixels in the cropped image
        count = cv.countNonZero(imgCrop)
        

        if count < 900:
             color = (0, 255, 0)
             thickness = 5
             spaceCounter += 1
        else:
             color = (0, 0, 255)
             thickness = 2

        cv.rectangle(img, pos, (pos[0] + width, pos[1] + height), color, thickness)
        cvzone.putTextRect(img, str(count), (x, y + height - 3), scale=1, thickness=1, offset=0, colorR=color)
    
    cvzone.putTextRect(img, f'Free: {spaceCounter}/{len(posList)}', (100,50), scale=3, thickness=5, offset=20, colorR=(0,200,0))
    

while True:
    # to loop the video
    if cap.get(cv.CAP_PROP_POS_FRAMES) == cap.get(cv.CAP_PROP_FRAME_COUNT):
        cap.set(cv.CAP_PROP_POS_FRAMES, 0)

    success, img = cap.read()

    # convert image to grayscale and blur
    imgGray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    imgBlur = cv.GaussianBlur(imgGray, (3,3), 1)
    # Convert to a binary image
    imgThreshold = cv.adaptiveThreshold(imgBlur, 255, cv.ADAPTIVE_THRESH_GAUSSIAN_C, cv.THRESH_BINARY_INV, 25, 16)
    imgMedian = cv.medianBlur(imgThreshold, 5)

    # To make the pixels thicker
    kernal = np.ones((3,3), np.uint8)
    imgDilate = cv.dilate(imgMedian, kernal, iterations=1) 

    checkParkingSpace(imgDilate)

    # for pos in posList:
    #     cv.rectangle(img, pos, (pos[0] + width, pos[1] + height), (255,0,255), 2)
    
    cv.imshow("Image", img)
    # cv.imshow("ImageBlur", imgBlur)
    # cv.imshow("ImageMedian", imgMedian)
    cv.waitKey(10)
import cv2 as cv
import mediapipe as mp
from mediapipe.tasks.python import vision
import time

cap = cv.VideoCapture(0)
if not cap.isOpened():
    print("Camera failed to open.")
    exit()
# Capture frame by frame
while True:
    ret, frame = cap.read()

    # If the frames cant be read then exit
    if not ret:
        print("Frame could not be read.")
        break
    grey = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    # Now display the frames back in grey.
    cv.imshow('display_grey', grey)
    cv.imshow('display_regular', frame)

    # press q to cancel the process
    if cv.waitKey(1) == ord('q'):
        break

# Release the capture
cap.release()
cv.destroyAllWindows()
from djitellopy import tello
from time import sleep
import cv2

# connect to tello
mytel = tello.Tello()
mytel.connect()
print(mytel.get_battery())

mytel.streamon()
while True:
    img = mytel.get_frame_read().frame
    img = cv2.resize(img, (360, 240))
    cv2.imshow('Image',img)
    cv2.waitKey(1)
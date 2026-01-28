from djitellopy import tello
from time import sleep

# connect to tello
mytel = tello.Tello()
mytel.connect()
print(mytel.get_battery())

mytel.takeoff()
sleep(3)
mytel.land()
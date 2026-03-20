from djitellopy import tello
from time import sleep

# connect to tello
mytel = tello.Tello()
mytel.connect()
print(mytel.get_battery())

mytel.takeoff()
mytel.send_rc_control(30, 0, 0, 30)
sleep(7)
mytel.send_rc_control(0, 0, 0, 0)
mytel.land()
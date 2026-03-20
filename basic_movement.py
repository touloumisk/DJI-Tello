from djitellopy import tello
from time import sleep

# connect to tello
mytel = tello.Tello()
mytel.connect()
print(mytel.get_battery())

mytel.takeoff()
# modify the following line
# left_right_velocity > 0 move to the right, <0  move to the left
# forward_backward_velocity > 0 move forward, <0 move backward
# up_down_velocity > 0 move upwards, <0 move downwards
# yaw_velocity > 0 rotate to the right, <0 rotate to the left
mytel.send_rc_control(15, 0, 0, 25)
sleep(3)
mytel.send_rc_control(0, 0, 0, 0)
mytel.land()
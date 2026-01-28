#library imports
import pygame
from djitellopy import tello
import cv2

# speed and rotation constants
SPEED = 30
ROTATE = 30

# basic controller for movement
class ControlMovement:
    def __init__(self, drone):
        self.drone = drone
        self.flying = False

    #returns vector for movement from presed buttons
    def keyboard_rc(self):
        keys = pygame.key.get_pressed()
        lr = fb = ud = yaw = 0

        if keys[pygame.K_RIGHT]: lr = -SPEED
        elif keys[pygame.K_LEFT]: lr = SPEED

        if keys[pygame.K_UP]: fb = SPEED
        elif keys[pygame.K_DOWN]: fb = -SPEED

        if keys[pygame.K_w]: ud = SPEED
        elif keys[pygame.K_s]: ud = -SPEED

        if keys[pygame.K_d]: yaw = ROTATE
        elif keys[pygame.K_a]: yaw = -ROTATE

        return lr, fb, ud, yaw

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not self.flying:
                self.drone.takeoff()
                self.flying = True
            elif event.key == pygame.K_l and self.flying:
                self.drone.land()
                self.flying = False

def frame_to_pygame_surface(frame_bgr):
    frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    frame_rgb = cv2.resize(frame_rgb, (400, 300))
    return pygame.surfarray.make_surface(frame_rgb.swapaxes(0, 1))

#initialize tello
mytel = tello.Tello()
mytel.connect()
print("Battery:", mytel.get_battery(), "%")
mytel.streamon()
frame_read = mytel.get_frame_read()

#initialize pygame
pygame.init()
win = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Tello Keyboard Control")
clock = pygame.time.Clock()

#init controller
controller = ControlMovement(mytel)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        controller.handle_event(event)

    frame = frame_read.frame
    win.blit(frame_to_pygame_surface(frame), (0, 0))
    pygame.display.flip()

    lr, fb, ud, yaw = controller.keyboard_rc()

    if controller.flying:
        mytel.send_rc_control(lr, fb, ud, yaw)
    else:
        mytel.send_rc_control(0, 0, 0, 0)

    clock.tick(25)

try:
    if controller.flying:
        mytel.land()
except:
    pass

mytel.streamoff()
mytel.end()
pygame.quit()

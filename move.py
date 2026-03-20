import pygame
import time
import sys
from djitellopy import tello


class DroneCMD:
    SPEED = 50
    GAP = 0.05

    def __init__(self):
        self.drone = tello.Tello()
        self.drone.connect()
        print(self.drone.get_battery())
        self.set_status(True, False)

    def get_status(self):
        return [self.running, self.flying]

    def set_status(self, running, flying):
        self.running = running
        self.flying = flying

    def take_off(self):
        self.drone.takeoff()
        self.set_status(True, True)

    def land(self):
        self.drone.send_rc_control(0, 0, 0, 0)
        self.drone.land()
        self.set_status(False, False)

    def move_rc(self, v):
        v = [i * self.SPEED for i in v]
        print(v)
        self.drone.send_rc_control(v[0], v[1], v[2], v[3])


class ControlHandler:
    def __init__(self):
        pygame.init()
        display = pygame.display.set_mode((300, 300))

    def handle_kb_event(self, event):
        lr_vel, fb_val, up_vel, yaw_vel = 0, 0, 0, 0
        # checking if keydown event happened or not
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                lr_vel = 1
            elif event.key == pygame.K_LEFT:
                lr_vel = -1

            if event.key == pygame.K_UP:
                fb_val = -1
            elif event.key == pygame.K_DOWN:
                fb_val = 1

            if event.key == pygame.K_w:
                up_vel = 1
            elif event.key == pygame.K_s:
                up_vel = -1

            if event.key == pygame.K_d:
                yaw_vel = 1
            elif event.key == pygame.K_a:
                yaw_vel = -1

        return [lr_vel, fb_val, up_vel, yaw_vel]


ctrl_handler = ControlHandler()
drone_handler = DroneCMD()
while drone_handler.running:
    # creating a loop to check events that
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if not drone_handler.flying:
                    drone_handler.take_off()
                else:
                    drone_handler.land()
                    pygame.quit()
                    sys.exit()
            elif event.key in [pygame.K_ESCAPE, pygame.K_q, pygame.QUIT]:
                drone_handler.land()
                pygame.quit()
                sys.exit()
            else:
                if drone_handler.flying:
                    mv_vector = ctrl_handler.handle_kb_event(event)
                    drone_handler.move_rc(mv_vector)
                    print(mv_vector)
            time.sleep(drone_handler.GAP)
        # print(status)

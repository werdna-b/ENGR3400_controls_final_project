"""
runs the serial comms for the board and does position control
information

Vision system & control algorithm (Main.py) -> desired angle
of board, output rpm via serial (serial.py) -> microcontroller

"""

"""
TODOs

- [x] serial only reads when there's data in the buffer

- [x] offload floating point math into python

- [x] call from external python file

- [ ] intelligent motion: set a maximum acceleration, doing that
calculation in python, not on the microcontroller (maybe this needs done in the main control algorithm)
"""

import time

from microcontroller import Microcontroller

def main():

    try:
        controller = Microcontroller(port="/dev/ttyACM0", baudrate=9600)
    finally:
        pass

    rpm = 12
    steps_per_rev = int(3200)
    steps_per_sec = rpm * steps_per_rev // 60

    try:
        while(True):
            controller.send(steps_per_sec)
            print(controller.read())
            time.sleep(2)
    finally:
        controller.close()

def move_to_angle():
    """
    moves the board to desired angle, then stops the stepper motor
    """
    pass


if __name__ == "__main__":
    main()

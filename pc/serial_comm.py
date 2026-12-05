'''
runs the serial comms for the board and does position control
information

Vision system & control algorithm (Main.py) -> desired angle
of board, output rpm via serial (serial.py) -> microcontroller

'''


'''
TODOs

- [x] serial only reads when there's data in the buffer

- [x] offload floating point math into python

- [ ] call from external program

- [ ] intelligent motion: set a maximum acceleration, doing that
calculation in python, not on the microcontroller (maybe this needs done in the main control algorithm)
'''

import serial
import time


def main():
    rpm = 12
    steps_per_rev = int(3200);
    steps_per_sec = rpm * steps_per_rev // 60

    with serial.Serial(port='/dev/ttyACM0', baudrate=9600, timeout=1) as ser:
        time.sleep(2)  # Wait for device reset (common with Arduinos)

        while(True):
            ser.write(f"{steps_per_sec}\n".encode('ascii'))
            while ser.in_waiting > 0:
                response = ser.readline().decode('utf-8').strip()
            print(f"Received: {response}")
            time.sleep(2)


def move_to_angle():
    '''
    moves the board to desired angle, then stops the stepper motor
    '''
    pass


if __name__ == "__main__":
    main()

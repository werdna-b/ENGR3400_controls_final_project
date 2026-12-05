'''
runs the serial comms for the board and does position control information

Vision system & control algorithm (Main.py) -> desired angle of board, output rpm via serial (serial.py) -> microcontroller

'''

import serial
import time

print(serial.__file__)

def main():
    with serial.Serial(port='/dev/ttyACM0', baudrate=9600, timeout=1) as ser:
        time.sleep(2)  # Wait for device reset (common with Arduinos)

        while(True):
            ser.write(b'56\n')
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

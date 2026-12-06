import serial
import time


class Microcontroller:
    def __init__(self, port="/dev/ttyACM0", baudrate=9600):
        self.ser = serial.Serial(port=port, baudrate=baudrate, timeout=1)

        time.sleep(2)  # Wait for microcontroller reset

    def send(self, message):
        self.ser.write(f"{message}\n".encode("ascii"))

    def read(self):
        if self.ser.in_waiting > 0:
            return self.ser.readline().decode("ascii").strip()
        return None

    def close(self):
        self.ser.close()

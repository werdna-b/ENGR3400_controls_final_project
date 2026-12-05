#include <AccelStepper.h>

const int STEP_PIN = 3;
const int DIR_PIN = 2;

AccelStepper stepper(AccelStepper::DRIVER, STEP_PIN, DIR_PIN);

const int stepsPerRev = 3200;

void setup() {
  Serial.begin(9600);

  stepper.setMinPulseWidth(10);
  stepper.setMaxSpeed(4000);
  stepper.setSpeed(0);

  Serial.println("Ready! Enter target RPM:");
}

void loop() {
  if (Serial.available() > 0) {
        
    int stepsPerSec = Serial.parseInt();

    while (Serial.available() > 0) {
      Serial.read();
    }

    stepper.setSpeed(stepsPerSec);

    Serial.println("Steps/sec: " + String(stepsPerSec));
  }

  stepper.runSpeed();
}

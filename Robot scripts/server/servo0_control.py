#!/usr/bin/env python3
import time
from adafruit_servokit import ServoKit

# Initialize the servo controller (16 channels)
kit = ServoKit(channels=16)

print("Testing servo on port 0")

# Test different angles
print("Moving to 0 degrees")
kit.servo[0].angle = 0
time.sleep(1)

print("Moving to 90 degrees")
kit.servo[0].angle = 90
time.sleep(1)

print("Moving to 180 degrees")
kit.servo[0].angle = 180
time.sleep(1)

print("Back to center")
kit.servo[0].angle = 90
time.sleep(1)

print("Done!")

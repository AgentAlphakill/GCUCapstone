#!/usr/bin/env python3
import time
import sys
sys.path.append('/home/kianjk/adeept_picar-b/server')

# Import Adeept's servo module
from servo import Servo

# Create servo on channel 0
servo0 = Servo()

print("Testing servo on channel 0")

servo0.setServoAngle(0, 0)    # Channel 0, angle 0
time.sleep(1)

servo0.setServoAngle(0, 90)   # Channel 0, angle 90
time.sleep(1)

servo0.setServoAngle(0, 180)  # Channel 0, angle 180
time.sleep(1)

print("Done!")

#!/usr/bin/env python3
import time
import Adafruit_PCA9685

# Initialize PCA9685 at address 0x40
pwm = Adafruit_PCA9685.PCA9685(address=0x40)
pwm.set_pwm_freq(50)  # 50Hz for servos

# Servo on channel 0
channel = 0

print("Testing servo on channel 0")

# Servo pulse lengths (adjust these if needed)
servo_min = 150  # Min pulse length 
servo_max = 600  # Max pulse length

print("Position 1")
pwm.set_pwm(channel, 0, servo_min)
time.sleep(1)

print("Position 2 (center)")
pwm.set_pwm(channel, 0, (servo_min + servo_max) // 2)
time.sleep(1)

print("Position 3")
pwm.set_pwm(channel, 0, servo_max)
time.sleep(1)

print("Done!")

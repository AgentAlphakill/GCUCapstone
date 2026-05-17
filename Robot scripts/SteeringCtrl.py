#!/usr/bin/env python3
# File name   : SteeringTest.py
# Website     : www.Adeept.com
# Description : Test front wheel steering servo
# Author      : Modified for Sprint 1
# Date        : 2025/01/28

import time
from board import SCL, SDA
import busio
from adafruit_motor import servo
from adafruit_pca9685 import PCA9685

# Initialize I2C and PCA9685
i2c = busio.I2C(SCL, SDA)
pca = PCA9685(i2c, address=0x40)
pca.frequency = 50

# Servo channel for steering (usually channel 0 on PiCar Pro)
STEERING_CHANNEL = 0

# Steering angles
CENTER = 90      # Straight ahead
LEFT = 45        # Turn left
RIGHT = 135      # Turn right

def set_steering_angle(angle):
    """Set the steering servo to a specific angle"""
    steering_servo = servo.Servo(pca.channels[STEERING_CHANNEL], 
                                  min_pulse=500, 
                                  max_pulse=2400, 
                                  actuation_range=180)
    steering_servo.angle = angle
    print(f"Steering angle: {angle}°")

def test_steering():
    """Move steering left and right 3 times"""
    print("Starting steering test...")
    print("Front wheels will turn left and right 3 times\n")
    
    # Start at center
    set_steering_angle(CENTER)
    time.sleep(1)
    
    # Turn left and right 3 times
    for i in range(3):
        print(f"\n--- Cycle {i + 1} of 3 ---")
        
        # Turn left
        print("Turning LEFT")
        set_steering_angle(LEFT)
        time.sleep(1.5)
        
        # Return to center
        print("Returning to CENTER")
        set_steering_angle(CENTER)
        time.sleep(1)
        
        # Turn right
        print("Turning RIGHT")
        set_steering_angle(RIGHT)
        time.sleep(1.5)
        
        # Return to center
        print("Returning to CENTER")
        set_steering_angle(CENTER)
        time.sleep(1)
    
    print("\n✓ Steering test complete!")
    print("Wheels are centered.")

if __name__ == "__main__":
    try:
        test_steering()
    except KeyboardInterrupt:
        print("\n\nCtrl+C detected. Centering wheels...")
        set_steering_angle(CENTER)
    finally:
        pca.deinit()
        print("PCA9685 resources released.")
#!/usr/bin/env python3
import time
import Adafruit_PCA9685
from move_fixed import setup, move, motorStop, destroy

# Setup servo
print("Setting up servo...")
servo_pwm = Adafruit_PCA9685.PCA9685(address=0x40)
servo_pwm.set_pwm_freq(50)
servo_channel = 0

# Servo positions
SERVO_LEFT = 150
SERVO_CENTER = 375
SERVO_RIGHT = 600

def set_servo(position):
    """Set servo position"""
    servo_pwm.set_pwm(servo_channel, 0, position)
    print(f"Servo set to {position}")

# Initialize motors
print("Setting up motors...")
setup()

try:
    speed_set = 50
    
    # Test 1: Forward with center steering
    print("\n1. Forward straight")
    set_servo(SERVO_CENTER)
    time.sleep(0.5)  # Wait for servo to move
    move(speed_set, 'forward', 'no', 0.8)
    time.sleep(2)
    
    # Test 2: Forward with right turn
    print("\n2. Forward + Right turn")
    set_servo(SERVO_RIGHT)
    time.sleep(0.5)  # Wait for servo to move
    move(speed_set, 'forward', 'no', 0.8)
    time.sleep(2)
    
    # Test 3: Forward with left turn
    print("\n3. Forward + Left turn")
    set_servo(SERVO_LEFT)
    time.sleep(0.5)  # Wait for servo to move
    move(speed_set, 'forward', 'no', 0.8)
    time.sleep(2)
    
    # Test 4: Straighten and stop
    print("\n4. Straighten wheels")
    motorStop()
    set_servo(SERVO_CENTER)
    time.sleep(1)  # Give servo time to center
    
    print("\nDone!")
    
except KeyboardInterrupt:
    print("\nInterrupted!")
finally:
    motorStop()
    time.sleep(0.3)
    set_servo(SERVO_CENTER)
    time.sleep(0.5)  # Make sure servo centers before cleanup
    destroy()

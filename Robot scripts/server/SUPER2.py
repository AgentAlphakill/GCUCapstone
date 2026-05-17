#!/usr/bin/env python3
import time
from gpiozero import Motor, Servo

motor_left = Motor(forward=27, backward=18, enable=17)
motor_right = Motor(forward=26, backward=21, enable=4)
steering_servo = Servo(0)

def motorStop():
    motor_left.stop()
    motor_right.stop()

def drive_forward(speed=0.5):
    motor_left.forward(speed)
    motor_right.forward(speed)

def drive_backward(speed=0.5):
    motor_left.backward(speed)
    motor_right.backward(speed)

def steer_center():
    steering_servo.mid()

def steer_left(amount=1.0):
    steering_servo.value = -amount

def steer_right(amount=1.0):
    steering_servo.value = amount

try:
    speed = 0.5
    
    print("Centering steering...")
    steer_center()
    time.sleep(1)
    
    print("Moving forward...")
    drive_forward(speed)
    time.sleep(2)
    motorStop()
    time.sleep(1)
    
    print("Moving backward...")
    drive_backward(speed)
    time.sleep(2)
    motorStop()
    time.sleep(1)
    
    print("Turning LEFT...")
    steer_left(1.0)
    time.sleep(0.3)
    drive_forward(speed)
    time.sleep(2)
    motorStop()
    steer_center()
    time.sleep(1)
    
    print("Turning RIGHT...")
    steer_right(1.0)
    time.sleep(0.3)
    drive_forward(speed)
    time.sleep(2)
    motorStop()
    steer_center()
    
    print("Done!")

except KeyboardInterrupt:
    print("\nStopped")
finally:
    motorStop()
    steer_center()#!/usr/bin/env python3
# PiCar movement with actual servo steering
import time
from gpiozero import Motor, Servo

# Motors
motor_left = Motor(forward=27, backward=18, enable=17)
motor_right = Motor(forward=26, backward=21, enable=4)

# Steering servo on GPIO 0
steering_servo = Servo(0)

def motorStop():
    """Stop both motors"""
    motor_left.stop()
    motor_right.stop()

def drive_forward(speed=0.5):
    """Drive both motors forward"""
    motor_left.forward(speed)
    motor_right.forward(speed)

def drive_backward(speed=0.5):
    """Drive both motors backward"""
    motor_left.backward(speed)
    motor_right.backward(speed)

def steer_center():
    """Center the steering"""
    steering_servo.mid()

def steer_left(amount=1.0):
    """Steer left (amount: 0.0 to 1.0, where 1.0 is full left)"""
    steering_servo.value = -amount

def steer_right(amount=1.0):
    """Steer right (amount: 0.0 to 1.0, where 1.0 is full right)"""
    steering_servo.value = amount

try:
    speed = 0.5  # 50% motor speed
    
    print("Centering steering...")
    steer_center()
    time.sleep(1)
    
    print("Moving forward (straight)...")
    drive_forward(speed)
    time.sleep(2)
    motorStop()
    steer_center()

#!/usr/bin/env python3
# Combined motor and servo control for Adeept PiCar-Pro

import time
import RPi.GPIO as GPIO
import Adafruit_PCA9685

# Motor pin definitions
Motor_A_EN = 4
Motor_B_EN = 17
Motor_A_Pin1 = 14
Motor_A_Pin2 = 15
Motor_B_Pin1 = 27
Motor_B_Pin2 = 18

# Direction constants
Dir_forward = 0
Dir_backward = 1
left_forward = 0
left_backward = 1
right_forward = 0
right_backward = 1

pwm_A = None
pwm_B = None

# Servo setup
servo_pwm = Adafruit_PCA9685.PCA9685(address=0x40)
servo_pwm.set_pwm_freq(50)
servo_channel = 0

# Servo positions
SERVO_LEFT = 150
SERVO_CENTER = 375
SERVO_RIGHT = 600

def motorStop():
    """Stop all motors"""
    GPIO.output(Motor_A_Pin1, GPIO.LOW)
    GPIO.output(Motor_A_Pin2, GPIO.LOW)
    GPIO.output(Motor_B_Pin1, GPIO.LOW)
    GPIO.output(Motor_B_Pin2, GPIO.LOW)
    if pwm_A:
        pwm_A.ChangeDutyCycle(0)
    if pwm_B:
        pwm_B.ChangeDutyCycle(0)

def setup():
    """Initialize motors and PWM"""
    global pwm_A, pwm_B
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(Motor_A_EN, GPIO.OUT)
    GPIO.setup(Motor_B_EN, GPIO.OUT)
    GPIO.setup(Motor_A_Pin1, GPIO.OUT)
    GPIO.setup(Motor_A_Pin2, GPIO.OUT)
    GPIO.setup(Motor_B_Pin1, GPIO.OUT)
    GPIO.setup(Motor_B_Pin2, GPIO.OUT)
    
    motorStop()
    
    # Initialize PWM
    pwm_A = GPIO.PWM(Motor_A_EN, 1000)
    pwm_B = GPIO.PWM(Motor_B_EN, 1000)
    pwm_A.start(0)
    pwm_B.start(0)

def motor_left(status, direction, speed):
    """Control left motor"""
    if status == 0:  # stop
        GPIO.output(Motor_B_Pin1, GPIO.LOW)
        GPIO.output(Motor_B_Pin2, GPIO.LOW)
        if pwm_B:
            pwm_B.ChangeDutyCycle(0)
    else:
        if direction == Dir_backward:
            GPIO.output(Motor_B_Pin1, GPIO.HIGH)
            GPIO.output(Motor_B_Pin2, GPIO.LOW)
            pwm_B.ChangeDutyCycle(speed)
        elif direction == Dir_forward:
            GPIO.output(Motor_B_Pin1, GPIO.LOW)
            GPIO.output(Motor_B_Pin2, GPIO.HIGH)
            pwm_B.ChangeDutyCycle(speed)

def motor_right(status, direction, speed):
    """Control right motor"""
    if status == 0:  # stop
        GPIO.output(Motor_A_Pin1, GPIO.LOW)
        GPIO.output(Motor_A_Pin2, GPIO.LOW)
        if pwm_A:
            pwm_A.ChangeDutyCycle(0)
    else:
        if direction == Dir_forward:
            GPIO.output(Motor_A_Pin1, GPIO.HIGH)
            GPIO.output(Motor_A_Pin2, GPIO.LOW)
            pwm_A.ChangeDutyCycle(speed)
        elif direction == Dir_backward:
            GPIO.output(Motor_A_Pin1, GPIO.LOW)
            GPIO.output(Motor_A_Pin2, GPIO.HIGH)
            pwm_A.ChangeDutyCycle(speed)

def set_servo(position):
    """Set servo position"""
    servo_pwm.set_pwm(servo_channel, 0, position)

def drive(speed, direction, steer):
    """
    Main drive function
    speed: 0-100
    direction: 'forward', 'backward', 'stop'
    steer: 'left', 'right', 'center'
    """
    # Set steering first
    if steer == 'left':
        set_servo(SERVO_LEFT)
    elif steer == 'right':
        set_servo(SERVO_RIGHT)
    else:  # center
        set_servo(SERVO_CENTER)
    
    # Then set motors
    if direction == 'forward':
        motor_left(1, left_forward, speed)
        motor_right(1, right_forward, speed)
    elif direction == 'backward':
        motor_left(1, left_backward, speed)
        motor_right(1, right_backward, speed)
    elif direction == 'stop':
        motorStop()

def destroy():
    """Clean up GPIO"""
    global pwm_A, pwm_B
    try:
        if pwm_A:
            pwm_A.stop()
            pwm_A = None
        if pwm_B:
            pwm_B.stop()
            pwm_B = None
    except:
        pass
    motorStop()
    GPIO.cleanup()

if __name__ == '____main__':
    try:
        speed_set = 50
        setup()
        
        print("Forward straight")
        drive(speed_set, 'forward', 'center')
        time.sleep(2)
        
        print("Forward + turn right")
        drive(speed_set, 'forward', 'right')
        time.sleep(2)
        
        print("Forward + turn left")
        drive(speed_set, 'forward', 'left')
        time.sleep(2)
        
        print("Forward straight again")
        drive(speed_set, 'forward', 'center')
        time.sleep(2)
        
        print("Stopping")
        drive(0, 'stop', 'center')
        
        print("Done!")
        
    except KeyboardInterrupt:
        destroy()

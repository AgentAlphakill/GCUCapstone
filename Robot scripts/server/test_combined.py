#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO
import Adafruit_PCA9685

print("Starting setup...")

# Motor pins
Motor_A_EN = 4
Motor_B_EN = 17
Motor_A_Pin1 = 14
Motor_A_Pin2 = 15
Motor_B_Pin1 = 27
Motor_B_Pin2 = 18

# Setup GPIO
print("Setting up GPIO...")
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(Motor_A_EN, GPIO.OUT)
GPIO.setup(Motor_B_EN, GPIO.OUT)
GPIO.setup(Motor_A_Pin1, GPIO.OUT)
GPIO.setup(Motor_A_Pin2, GPIO.OUT)
GPIO.setup(Motor_B_Pin1, GPIO.OUT)
GPIO.setup(Motor_B_Pin2, GPIO.OUT)

# Setup PWM for motors
print("Setting up motor PWM...")
pwm_A = GPIO.PWM(Motor_A_EN, 1000)
pwm_B = GPIO.PWM(Motor_B_EN, 1000)
pwm_A.start(0)
pwm_B.start(0)

# Setup servo
print("Setting up servo...")
servo_pwm = Adafruit_PCA9685.PCA9685(address=0x40)
servo_pwm.set_pwm_freq(50)

print("\nTest 1: Center servo")
servo_pwm.set_pwm(0, 0, 375)
time.sleep(1)

print("Test 2: Turn servo left")
servo_pwm.set_pwm(0, 0, 150)
time.sleep(1)

print("Test 3: Turn servo right")
servo_pwm.set_pwm(0, 0, 600)
time.sleep(1)

print("Test 4: Center servo again")
servo_pwm.set_pwm(0, 0, 375)
time.sleep(1)

print("\nTest 5: Motors forward at 50% speed")
GPIO.output(Motor_A_Pin1, GPIO.HIGH)
GPIO.output(Motor_A_Pin2, GPIO.LOW)
GPIO.output(Motor_B_Pin1, GPIO.LOW)
GPIO.output(Motor_B_Pin2, GPIO.HIGH)
pwm_A.ChangeDutyCycle(50)
pwm_B.ChangeDutyCycle(50)
time.sleep(2)

print("Test 6: Stop motors")
GPIO.output(Motor_A_Pin1, GPIO.LOW)
GPIO.output(Motor_A_Pin2, GPIO.LOW)
GPIO.output(Motor_B_Pin1, GPIO.LOW)
GPIO.output(Motor_B_Pin2, GPIO.LOW)
pwm_A.ChangeDutyCycle(0)
pwm_B.ChangeDutyCycle(0)

print("\nCleaning up...")
pwm_A.stop()
pwm_B.stop()
GPIO.cleanup()
print("Done!")

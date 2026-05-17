#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

print("This will test if GPIO 17 controls a second motor")
print("Make sure you can see both wheels!\n")

Motor_B_EN = 17
Motor_B_Pin1 = 27
Motor_B_Pin2 = 18

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(Motor_B_EN, GPIO.OUT)
GPIO.setup(Motor_B_Pin1, GPIO.OUT)
GPIO.setup(Motor_B_Pin2, GPIO.OUT)

pwm = GPIO.PWM(Motor_B_EN, 1000)
pwm.start(0)

print("Spinning motor on GPIO 17 (Motor B enable)...")
GPIO.output(Motor_B_Pin1, GPIO.LOW)
GPIO.output(Motor_B_Pin2, GPIO.HIGH)
pwm.ChangeDutyCycle(60)
time.sleep(3)

pwm.stop()
GPIO.cleanup()

print("\nWhich motor(s) spun?")
print("1) Left motor only")
print("2) Right motor only")  
print("3) Both motors")
print("4) No motor")

response = input("Enter number: ")
print(f"You answered: {response}")

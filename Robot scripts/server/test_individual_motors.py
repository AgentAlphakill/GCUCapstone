#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

Motor_A_EN = 4
Motor_B_EN = 17
Motor_A_Pin1 = 14
Motor_A_Pin2 = 15
Motor_B_Pin1 = 27
Motor_B_Pin2 = 18

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(Motor_A_EN, GPIO.OUT)
GPIO.setup(Motor_B_EN, GPIO.OUT)
GPIO.setup(Motor_A_Pin1, GPIO.OUT)
GPIO.setup(Motor_A_Pin2, GPIO.OUT)
GPIO.setup(Motor_B_Pin1, GPIO.OUT)
GPIO.setup(Motor_B_Pin2, GPIO.OUT)

pwm_A = GPIO.PWM(Motor_A_EN, 1000)
pwm_B = GPIO.PWM(Motor_B_EN, 1000)
pwm_A.start(0)
pwm_B.start(0)

try:
    print("Testing MOTOR A (Right) - Forward")
    GPIO.output(Motor_A_Pin1, GPIO.HIGH)
    GPIO.output(Motor_A_Pin2, GPIO.LOW)
    pwm_A.ChangeDutyCycle(50)
    time.sleep(2)
    pwm_A.ChangeDutyCycle(0)
    time.sleep(1)
    
    print("Testing MOTOR B (Left) - Forward")
    GPIO.output(Motor_B_Pin1, GPIO.LOW)
    GPIO.output(Motor_B_Pin2, GPIO.HIGH)
    pwm_B.ChangeDutyCycle(50)
    time.sleep(2)
    pwm_B.ChangeDutyCycle(0)
    
    print("Done! Which motor(s) ran?")
    
except KeyboardInterrupt:
    pass
finally:
    pwm_A.stop()
    pwm_B.stop()
    GPIO.cleanup()

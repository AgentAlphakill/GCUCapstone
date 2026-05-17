#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

Motor_A_EN = 4

# Test different direction pin combinations one at a time
tests = [
    (27, 18, "Using Motor B direction pins"),
    (22, 23, "Alternative set 1"),
    (24, 25, "Alternative set 2"),
]

for pin1, pin2, description in tests:
    print(f"\n{'='*50}")
    print(f"Testing: {description}")
    print(f"EN={Motor_A_EN}, Pin1={pin1}, Pin2={pin2}")
    print(f"{'='*50}")
    
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(Motor_A_EN, GPIO.OUT)
    GPIO.setup(pin1, GPIO.OUT)
    GPIO.setup(pin2, GPIO.OUT)
    
    pwm = GPIO.PWM(Motor_A_EN, 1000)
    pwm.start(0)
    
    print("Testing forward direction...")
    GPIO.output(pin1, GPIO.HIGH)
    GPIO.output(pin2, GPIO.LOW)
    pwm.ChangeDutyCycle(60)
    time.sleep(2)
    
    print("Testing reverse direction...")
    GPIO.output(pin1, GPIO.LOW)
    GPIO.output(pin2, GPIO.HIGH)
    pwm.ChangeDutyCycle(60)
    time.sleep(2)
    
    pwm.ChangeDutyCycle(0)
    pwm.stop()
    GPIO.cleanup()
    
    response = input("Did the motor spin in BOTH directions? (y/n): ")
    if response.lower() == 'y':
        print(f"\n✓✓✓ SUCCESS! Working pins found:")
        print(f"Motor A: EN={Motor_A_EN}, Pin1={pin1}, Pin2={pin2}")
        break
    
    print("Trying next combination...\n")

print("\nTest complete!")

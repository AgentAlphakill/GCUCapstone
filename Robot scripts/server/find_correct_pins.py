#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

# Test all possible motor pin combinations
test_pins = {
    "Set 1 (A pins)": {"EN": 4, "Pin1": 14, "Pin2": 15},
    "Set 2 (B pins)": {"EN": 17, "Pin1": 27, "Pin2": 18},
}

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

for name, pins in test_pins.items():
    print(f"\n=== Testing {name} ===")
    print(f"EN: {pins['EN']}, Pin1: {pins['Pin1']}, Pin2: {pins['Pin2']}")
    
    GPIO.setup(pins['EN'], GPIO.OUT)
    GPIO.setup(pins['Pin1'], GPIO.OUT)
    GPIO.setup(pins['Pin2'], GPIO.OUT)
    
    pwm = GPIO.PWM(pins['EN'], 1000)
    pwm.start(0)
    
    print("Direction 1...")
    GPIO.output(pins['Pin1'], GPIO.HIGH)
    GPIO.output(pins['Pin2'], GPIO.LOW)
    pwm.ChangeDutyCycle(50)
    time.sleep(2)
    pwm.ChangeDutyCycle(0)
    time.sleep(1)
    
    print("Direction 2...")
    GPIO.output(pins['Pin1'], GPIO.LOW)
    GPIO.output(pins['Pin2'], GPIO.HIGH)
    pwm.ChangeDutyCycle(50)
    time.sleep(2)
    
    pwm.stop()
    GPIO.output(pins['Pin1'], GPIO.LOW)
    GPIO.output(pins['Pin2'], GPIO.LOW)
    
    input(f"Did a motor run for {name}? Press Enter to continue...")

GPIO.cleanup()
print("\nDone! Tell me which set controlled which motor.")

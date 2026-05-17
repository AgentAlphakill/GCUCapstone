#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

# Try different enable pins
test_enable_pins = [4, 17, 22, 23, 24, 25]

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

for en_pin in test_enable_pins:
    try:
        print(f"\nTesting Enable Pin: GPIO {en_pin}")
        GPIO.setup(en_pin, GPIO.OUT)
        GPIO.setup(27, GPIO.OUT)  # Use known working direction pins
        GPIO.setup(18, GPIO.OUT)
        
        pwm = GPIO.PWM(en_pin, 1000)
        pwm.start(0)
        
        GPIO.output(27, GPIO.LOW)
        GPIO.output(18, GPIO.HIGH)
        pwm.ChangeDutyCycle(50)
        time.sleep(1)
        pwm.stop()
        
        response = input(f"Did motor run on GPIO {en_pin}? (y/n): ")
        if response.lower() == 'y':
            print(f"✓ GPIO {en_pin} WORKS!")
        
        GPIO.cleanup()
    except Exception as e:
        print(f"Error on GPIO {en_pin}: {e}")
        GPIO.cleanup()

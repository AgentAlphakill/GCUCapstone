#!/usr/bin/env python3
import time
import RPi.GPIO as GPIO

# We know GPIO 4 works for enable
# Now test which direction pins work
Motor_A_EN = 4
direction_pin_pairs = [
    (14, 15, "Original A pins"),
    (27, 18, "B direction pins"),
    (22, 23, "Alternative 1"),
    (24, 25, "Alternative 2"),
]

GPIO.setwarnings(False)

for pin1, pin2, name in direction_pin_pairs:
    GPIO.setmode(GPIO.BCM)
    print(f"\n=== Testing {name}: Pin1={pin1}, Pin2={pin2} ===")
    
    try:
        GPIO.setup(Motor_A_EN, GPIO.OUT)
        GPIO.setup(pin1, GPIO.OUT)
        GPIO.setup(pin2, GPIO.OUT)
        
        pwm = GPIO.PWM(Motor_A_EN, 1000)
        pwm.start(0)
        
        print("Direction 1 (Pin1 HIGH, Pin2 LOW)...")
        GPIO.output(pin1, GPIO.HIGH)
        GPIO.output(pin2, GPIO.LOW)
        pwm.ChangeDutyCycle(50)
        time.sleep(1.5)
        pwm.ChangeDutyCycle(0)
        time.sleep(0.5)
        
        print("Direction 2 (Pin1 LOW, Pin2 HIGH)...")
        GPIO.output(pin1, GPIO.LOW)
        GPIO.output(pin2, GPIO.HIGH)
        pwm.ChangeDutyCycle(50)
        time.sleep(1.5)
        
        pwm.stop()
        GPIO.cleanup()
        
        response = input(f"Did motor run in BOTH directions? (y/n): ")
        if response.lower() == 'y':
            print(f"✓ FOUND WORKING PINS: EN={Motor_A_EN}, Pin1={pin1}, Pin2={pin2}")
            break
            
    except Exception as e:
        print(f"Error: {e}")
        try:
            GPIO.cleanup()
        except:
            pass

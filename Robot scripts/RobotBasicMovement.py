import RPi.GPIO as GPIO
import time

# -------------------------------
# Motor pin definitions (BCM)
# -------------------------------
Motor_A_EN   = 4
Motor_A_Pin1 = 26
Motor_A_Pin2 = 21

Motor_B_EN   = 17
Motor_B_Pin1 = 27
Motor_B_Pin2 = 18

# -------------------------------
# Setup
# -------------------------------
def setup():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    pins = [
        Motor_A_EN, Motor_A_Pin1, Motor_A_Pin2,
        Motor_B_EN, Motor_B_Pin1, Motor_B_Pin2
    ]

    for pin in pins:
        GPIO.setup(pin, GPIO.OUT)

    global pwmA, pwmB
    pwmA = GPIO.PWM(Motor_A_EN, 1000)
    pwmB = GPIO.PWM(Motor_B_EN, 1000)

    pwmA.start(0)
    pwmB.start(0)

# -------------------------------
# Movement functions
# -------------------------------
def forward(speed=70):
    print("Moving forward")
    GPIO.output(Motor_A_Pin1, GPIO.HIGH)
    GPIO.output(Motor_A_Pin2, GPIO.LOW)
    GPIO.output(Motor_B_Pin1, GPIO.HIGH)
    GPIO.output(Motor_B_Pin2, GPIO.LOW)
    pwmA.ChangeDutyCycle(speed)
    pwmB.ChangeDutyCycle(speed)

def backward(speed=70):
    print("Moving backward")
    GPIO.output(Motor_A_Pin1, GPIO.LOW)
    GPIO.output(Motor_A_Pin2, GPIO.HIGH)
    GPIO.output(Motor_B_Pin1, GPIO.LOW)
    GPIO.output(Motor_B_Pin2, GPIO.HIGH)
    pwmA.ChangeDutyCycle(speed)
    pwmB.ChangeDutyCycle(speed)

def turn_left(speed=60):
    print("Turning left")
    GPIO.output(Motor_A_Pin1, GPIO.LOW)
    GPIO.output(Motor_A_Pin2, GPIO.HIGH)
    GPIO.output(Motor_B_Pin1, GPIO.HIGH)
    GPIO.output(Motor_B_Pin2, GPIO.LOW)
    pwmA.ChangeDutyCycle(speed)
    pwmB.ChangeDutyCycle(speed)

def turn_right(speed=60):
    print("Turning right")
    GPIO.output(Motor_A_Pin1, GPIO.HIGH)
    GPIO.output(Motor_A_Pin2, GPIO.LOW)
    GPIO.output(Motor_B_Pin1, GPIO.LOW)
    GPIO.output(Motor_B_Pin2, GPIO.HIGH)
    pwmA.ChangeDutyCycle(speed)
    pwmB.ChangeDutyCycle(speed)

def stop():
    print("Stopping")
    pwmA.ChangeDutyCycle(0)
    pwmB.ChangeDutyCycle(0)
    GPIO.output(Motor_A_Pin1, GPIO.LOW)
    GPIO.output(Motor_A_Pin2, GPIO.LOW)
    GPIO.output(Motor_B_Pin1, GPIO.LOW)
    GPIO.output(Motor_B_Pin2, GPIO.LOW)

# -------------------------------
# Main program
# -------------------------------
try:
    setup()

    forward()
    time.sleep(2)
    stop()
    time.sleep(1)

    backward()
    time.sleep(2)
    stop()
    time.sleep(1)

    turn_left()
    time.sleep(1)
    stop()
    time.sleep(1)

    turn_right()
    time.sleep(1)
    stop()

finally:
    GPIO.cleanup()
    print("GPIO cleanup complete")

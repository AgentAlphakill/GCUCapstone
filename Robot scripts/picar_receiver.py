#!/usr/bin/env python3
# picar_receiver.py - Run this on the follower PiCar

import socket
import json
from MotorCtrl import setup, move, motorStop, destroy
import Adafruit_PCA9685
import time

class PiCarReceiver:
    def __init__(self, port=5000):
        # Setup servo
        print("Setting up servo...")
        self.servo_pwm = Adafruit_PCA9685.PCA9685(address=0x40)
        self.servo_pwm.set_pwm_freq(50)
        self.servo_channel = 0
        
        self.SERVO_LEFT = 150
        self.SERVO_CENTER = 375
        self.SERVO_RIGHT = 600
        
        # Setup motors
        print("Setting up motors...")
        setup()
        
        # Setup socket server
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind(('0.0.0.0', port))
        self.server.listen(1)
        print(f"Receiver ready on port {port}...")
        print(f"Waiting for commands from leader PiCar...")
        
    def steer(self, position):
        """Set steering position"""
        if position == 'left':
            pwm = self.SERVO_LEFT
        elif position == 'center':
            pwm = self.SERVO_CENTER
        elif position == 'right':
            pwm = self.SERVO_RIGHT
        else:
            pwm = position
        self.servo_pwm.set_pwm(self.servo_channel, 0, pwm)
        time.sleep(0.1)
        
    def execute_command(self, command):
        """Execute received command"""
        cmd_type = command.get('type')
        
        if cmd_type == 'drive':
            direction = command.get('direction')
            steering = command.get('steering')
            duration = command.get('duration', 1)
            speed = command.get('speed', 50)
            
            print(f"Executing: {direction} + {steering} steering for {duration}s at speed {speed}")
            
            self.steer(steering)
            
            if direction == 'forward':
                move(speed, 'forward', 'no', 0.8)
            elif direction == 'backward':
                move(speed, 'backward', 'no', 0.8)
            else:
                motorStop()
                
            time.sleep(duration)
            motorStop()
            
        elif cmd_type == 'stop':
            print("Stopping")
            motorStop()
            self.steer('center')
            
    def run(self):
        """Listen for commands"""
        try:
            while True:
                print("\nWaiting for connection...")
                client, addr = self.server.accept()
                print(f"Connected to leader at {addr}")
                
                try:
                    data = client.recv(1024).decode()
                    if data:
                        command = json.loads(data)
                        print(f"Received command: {command}")
                        self.execute_command(command)
                        client.send(b"OK")
                except Exception as e:
                    print(f"Error executing command: {e}")
                finally:
                    client.close()
                    
        except KeyboardInterrupt:
            print("\n\nShutting down receiver...")
        finally:
            self.cleanup()
            
    def cleanup(self):
        """Clean shutdown"""
        print("Cleaning up...")
        self.steer('center')
        destroy()
        self.server.close()

if __name__ == '__main__':
    receiver = PiCarReceiver()
    receiver.run()

from machine import Pin, PWM
import time

# Set up GPIO Pin 0 (GP0) for PWM at 50Hz (standard servo frequency)
base_servo = PWM(Pin(0))
base_servo.freq(50)

def angle_to_duty(angle):
    # Safety clamp: prevent driving past physical 0-180 degree stops
    if angle < 0:
        angle = 0
    elif angle > 180:
        angle = 180
        
    # Linear mapping formula: converts 0-180 degrees -> 1638-8192 duty cycle
    duty = int(1638 + (angle / 180) * (8192 - 1638))
    return duty

def move_servo(servo, angle):
    duty = angle_to_duty(angle)
    servo.duty_u16(duty)
    print(f"Angle: {angle}° --> PWM Duty: {duty} / 65535")
    
while True:
    user_input = input("Enter target angle (0 to 180), or 'sweep': ")
    
    if user_input == "sweep":
        # Smooth sweep from 0 to 180 in 5-degree steps
        for deg in range(0, 181, 5):
            move_servo(base_servo, deg)
            time.sleep(0.03)
    elif user_input.isdigit():
        move_servo(base_servo, int(user_input))
    else:
        print("Enter a number from 0 to 180, or 'sweep'.")
            
        
    

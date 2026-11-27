from machine import Pin
import time

Led=Pin("LED", Pin.OUT)
#A 'for' loop repeats the indented block a set number of times
while True:
    for i in range(3):        # 3 short blinks (S)
        Led.value(1)           # 1 = ON
        time.sleep(0.15)                        
        Led.value(0)           # 0 = OFF
        time.sleep(0.15)
    
    time.sleep(0.4)

    for i in range(3):         # 3 long blinks (0)
        Led.value(1)
        time.sleep(0.5)
        Led.value(0)
        time.sleep(0.15)
    

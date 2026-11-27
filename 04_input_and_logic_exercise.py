from machine import Pin
import time

Led=Pin("LED", Pin.OUT)

def blink(times, on_time, off_time):
    for i in range(times):
        Led.value(1)
        time.sleep(on_time)
        Led.value(0)
        time.sleep(off_time)
        
while True:
    #input() pauses code and waits for figures typed in the bottom shell
    command = input("Type 'on', 'off', 'sos', or a number of blinks (1-10):")
    
    if command == "on":
        Led.value(1)
        print("LED turned ON")
        
    elif command == "off":
        Led.value(0)
        print("LED turned off")
        
    elif command == "sos":
        print("running SOS...")
        blink(3, 0.15, 0.1)
        time.sleep(0.3)
        blink(3, 0.5, 0.1)
        time.sleep(0.3)
        blink(3, 0.15, 0.1)
        
    elif command.isdigit():
        # input() always gives text (a string), so int() converts it to a whole number
        count = int(command)
        
        # Safety Check (clamping): prevents crazy numbers
        if count < 1 or count > 10:
            print("Safety Error: Pick a number between 1 and 10!")
        else:
            print("Blinking", count, "times...")
            blink(count, 0.2, 0.2)
            
    else:
        print("Unkown command. Try again!")
        
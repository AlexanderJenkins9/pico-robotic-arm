from machine import Pin
import time

Led=Pin("LED", Pin.OUT)

while True:
    Led.toggle()
    time.sleep(.5)
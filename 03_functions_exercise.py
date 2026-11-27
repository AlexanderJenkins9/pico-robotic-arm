from machine import Pin
import time

Led=Pin("LED", Pin.OUT)

# 'def' defines a brand-new command called blink()
# 'times' and 'on_time' and 'off_time' are inputs (parameters) passed into it
def blink(times, on_time, off_time):
    for i in range(times):
        Led.value(1)
        time.sleep(on_time)   # Controls only how long LED stays on
        Led.value(0)
        time.sleep(off_time)  # Controls only how long LED stays off
 #clean main loop
while True:
    blink(3, 0.15, 0.1)   # 3 quick flashes with tiny 0.1s gaps 
    time.sleep(0.3)
    blink(3, 0.6, 0.1)    # 3 long flashes, still with tiny 0.1s gaps
    time.sleep(0.3)
    blink(3, 0.15, 0.1)   
    time.sleep(1.0)
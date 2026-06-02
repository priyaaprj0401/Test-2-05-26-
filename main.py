from machine import Pin
import time

green = Pin(4, Pin.OUT)
yellow = Pin(5, Pin.OUT)
red = Pin(2, Pin.OUT)

button = Pin(15, Pin.IN, Pin.PULL_UP)

def off_all():
    green.off()
    yellow.off()
    red.off()

while True:
    # Emergency button
    if button.value() == 0:
        off_all()
        green.on()
        print("EMERGENCY GREEN")
        time.sleep(5)

    # GREEN
    off_all()
    green.on()
    print("GREEN")
    time.sleep(5)

    # YELLOW
    off_all()
    yellow.on()
    print("YELLOW")
    time.sleep(2)

    # RED
    off_all()
    red.on()
    print("RED")
    time.sleep(5)
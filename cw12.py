

import time
import board
import neopixel
import analogio
import simpleio   # Not a circuit python lib
import adafruit_thermistor   # This is not a built in function, I had to add it to the libs folder
pixels = neopixel.NeoPixel(board.NEOPIXEL, 10, brightness=.05) 







thermistor = adafruit_thermistor.Thermistor(
    board.TEMPERATURE, 10000, 10000, 25, 3950)

while True:
    temp_c = thermistor.temperature
    temp_f  = thermistor.temperature * 9 / 5 + 32
    print("Temperature is: %f C and %f F" % (temp_c, temp_f))

    time.sleep(0.25)
    if(temp_f > 78):
        pixels.fill((50, 146,150))

        
    
pixels[0] = (75, 220, 227)#glossy turquoise 
pixels[1] = (75, 220, 227)
pixels[2] = (75, 220, 227)
pixels[3] = (75, 220, 227)
pixels[4] = (75, 220, 227)
pixels[5] = (75, 220, 227)
pixels[6] = (75, 220, 227)
pixels[7] = (75, 220, 227)
pixels[8] = (75, 220, 227)
pixels[9] = (75, 220, 227)
pixels.fill((50, 146, 150))








    
    
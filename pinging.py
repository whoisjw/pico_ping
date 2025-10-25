from picographics import PicoGraphics, DISPLAY_PICO_EXPLORER
from pimoroni import Button, Buzzer
import time, network, utime, gc, secrets
import usocket as socket

#WiFi constants
WIFI = network.WLAN(network.STA_IF)

def ping(host):
    addr = socket.getaddrinfo(host, 80)[0][-1]
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    total_time = 0
    
    start_time = utime.ticks_ms()
    try:
        sock.connect(addr)
        end_time = utime.ticks_ms()
        total_time = end_time - start_time
        output = f"Ping to {host}: {total_time}ms"
        sock.close()
    except OSError as e:
        output = f"Ping to {host} failed: {e}"
    
    return output

def playtone(frequency):
    BUZZER.set_tone(frequency)


#HOSTS
RPIDNS01 = "rpi-dns01"

#Display constants
DISPLAY = PicoGraphics(display=DISPLAY_PICO_EXPLORER)
WHITE = DISPLAY.create_pen(255, 255, 255)
BG = DISPLAY.create_pen(32, 32, 64)

#Buzzer
BUZZER = Buzzer(0)

#Button constants
button_a = Button(12)
button_b = Button(13)
button_x = Button(14)
button_y = Button(15)

WIFI.active(True)
WIFI.connect(secrets.SSID, secrets.PASSWORD)

DISPLAY.set_pen(WHITE)
DISPLAY.text(str(WIFI.isconnected()), 20, 110, 200)
DISPLAY.update()

while True:
    DISPLAY.set_pen(BG)
    DISPLAY.clear()
    
    if button_x.is_pressed:
        DISPLAY.set_pen(WHITE)
        ping_result = ping(RPIDNS01)
        print(ping_result)
        DISPLAY.text(ping_result, 20, 110, 200)
        playtone(262)
        gc.collect()
    elif button_y.is_pressed:
        DISPLAY.set_pen(WHITE)
        DISPLAY.text("C=======8", 20, 110, 180)
    else:
        DISPLAY.set_pen(WHITE)
        DISPLAY.text("Press buttons to ping", 20, 110, 200)
    
    DISPLAY.update()
    playtone(-1)
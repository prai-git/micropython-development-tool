from machine import UART, Pin
from pyb import ADC
import time

uart = UART(2, baudrate=115200)

led = Pin("PA5", Pin.OUT)
button = Pin("PC13", Pin.IN, Pin.PULL_UP)

# ADC setup (adjust if needed)
try:
    adc = ADC(Pin('PA0'))
except:
    adc = None

def uart_write_demo():
    uart.write(b"Hello via ST-LINK VCP!\r\n")

def led_blink():
    uart.write(b"Starting LED blink. Press Ctrl+C to stop.\r\n")
    while True:
        led.value(1)
        time.sleep(0.5)
        led.value(0)
        time.sleep(0.5)

def button_detect():
    uart.write(b"Starting button detect. Press Ctrl+C to stop.\r\n")
    while True:
        if not button.value():
            uart.write(b"Button pressed!\r\n")
            time.sleep(0.2)  # debounce
        time.sleep(0.05)

def uart_echo():
    uart.write(b"Starting UART echo. Press Ctrl+C to stop.\r\n")
    line = b""
    while True:
        if uart.any():
            char = uart.read(1)
            if char in (b'\r', b'\n'):
                if line:
                    uart.write(b"Echo: " + line + b"\r\n")
                    line = b""
            else:
                line += char
        time.sleep(0.01)

def adc_read():
    if not adc:
        uart.write(b"ADC not initialized or not available.\r\n")
        return
    uart.write(b"Starting ADC read. Press Ctrl+C to stop.\r\n")
    while True:
        val = adc.read()
        voltage = val * 3.3 / 4095
        uart.write("ADC: {}, V: {:.2f}\r\n".format(val, voltage).encode())
        time.sleep(0.5)

def menu():
    uart.write(b"\r\nSelect function to run:\r\n")
    uart.write(b"1: UART Write Demo\r\n")
    uart.write(b"2: LED Blink\r\n")
    uart.write(b"3: Button Detect\r\n")
    uart.write(b"4: UART Echo\r\n")
    uart.write(b"5: ADC Read\r\n")
    uart.write(b"Enter choice: ")

    while True:
        if uart.any():
            choice = uart.read(1)
            if choice in b"123456":
                return choice
            else:
                uart.write(b"Invalid choice. Enter 1-5: ")

while True:
    ch = menu()
    if ch == b'1':
        uart_write_demo()
    elif ch == b'2':
        try:
            led_blink()
        except KeyboardInterrupt:
            uart.write(b"\r\nLED blink stopped.\r\n")
    elif ch == b'3':
        try:
            button_detect()
        except KeyboardInterrupt:
            uart.write(b"\r\nButton detect stopped.\r\n")
    elif ch == b'4':
        try:
            uart_echo()
        except KeyboardInterrupt:
            uart.write(b"\r\nUART echo stopped.\r\n")
    elif ch == b'5':
        try:
            adc_read()
        except KeyboardInterrupt:
            uart.write(b"\r\nADC read stopped.\r\n")

from machine import Pin, PWM
import utime

# Motor control pins
IN1 = Pin(2, Pin.OUT)  # Motor A
IN2 = Pin(3, Pin.OUT)
IN3 = Pin(4, Pin.OUT)  # Motor B
IN4 = Pin(5, Pin.OUT)

# PWM for speed (ENA, ENB)
ENA = PWM(Pin(6))
ENB = PWM(Pin(7))
ENA.freq(1000)  # 1 kHz frequency
ENB.freq(1000)

# set duty cycle (0–65535)
def set_speed(left_speed, right_speed):
    ENA.duty_u16(left_speed)
    ENB.duty_u16(right_speed)

def forward(speed=40000):
    IN1.value(1)
    IN2.value(0)
    IN3.value(1)
    IN4.value(0)
    set_speed(speed, speed)

def backward(speed=40000):
    IN1.value(0)
    IN2.value(1)
    IN3.value(0)
    IN4.value(1)
    set_speed(speed, speed)

def left(speed=40000):
    IN1.value(0)
    IN2.value(1)
    IN3.value(1)
    IN4.value(0)
    set_speed(speed, speed)

def right(speed=40000):
    IN1.value(1)
    IN2.value(0)
    IN3.value(0)
    IN4.value(1)
    set_speed(speed, speed)

def stop():
    IN1.value(0)
    IN2.value(0)
    IN3.value(0)
    IN4.value(0)
    set_speed(0, 0)

# --- Test sequence ---
print("Forward")
forward()
utime.sleep(5)

print("Stop")
stop()
utime.sleep(2)

print("Backward")
backward()
utime.sleep(5)

print("Stop")
stop()
utime.sleep(2)

print("Left")
left()
utime.sleep(5)

print("Stop")
stop()
utime.sleep(2)

print("Right")
right()
utime.sleep(5)

print("Stop")
stop()

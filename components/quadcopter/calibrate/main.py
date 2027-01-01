# ==============================================================================
# CENTAURI CALIBRATION SCRIPT
# https://github.com/TimHanewich/centauri
# ==============================================================================
# Copyright (C) 2026 Tim Hanewich
# 
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
# 
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
# 
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

# this is a lightweight script to re-calibrate all of the motors on the quadcopter.
# WARNING: DO THIS WITH PROPS OFF!




##### CONFIGURATION #####

# Important!
# You will be calibrating each ESC, one at a time
# Set the "motor" variable below to the motor number (1, 2, 3, or 4) that you will be calibrating this time
# Make sure you calibrate all four motors before moving on!

# 1 = Front Left
# 2 = Front Right
# 3 = Rear Left
# 4 = Rear Right

motor = 1

#########################





import machine
import time
import sys

# Check errors
if motor not in [1,2,3,4]:
    print("You must set `motor` variable to 1, 2, 3, or 4. You have it set to " + str(motor))
    print("Quitting script...")
    sys.exit()

# set up led
led = machine.Pin("LED", machine.Pin.OUT)

# Map motor to GPIO on Pico
print("Calibrating ESC for motor " + str(motor))
gpio_motor:int = {1:20, 2:21, 3:19, 4:22}[motor]
print("GPIO: " + str(gpio_motor)) 

# Set up on 100% throttle
print("Arming @ 100% throttle...")
target_hz:int = 250
motor:machine.PWM = machine.PWM(machine.Pin(gpio_motor), freq=target_hz, duty_ns=2000000)
led.on()

# Wait 5 seconds
print("Waiting 5 seconds...")
time.sleep(5.0)

# go to 0% throttle
print("Dropping to minimum throttle for calibration low point...")
motor.duty_ns(1_000_000)
led.off()

print("Calibration complete!")

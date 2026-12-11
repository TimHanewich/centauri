# ==============================================================================
# CENTAURI TRANSCEIVER PLATFORM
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

##### SETTINGS #####

# HC-12
hc12_uart_bus:int = 1     # the UART bus being used for the HC-12
hc12_uart_tx:int = 4      # GPIO number of the pico pin that will be used to send data to the HC-12
hc12_uart_rx:int = 5      # GPIO number of the pico pin that will be used to receive data from the HC-12
hc12_set:int = 6          # GPIO number of the SET pin used with the HC-12

# Serial connection to PC through USB (CP2102)
pc_uart_bus:int = 0
pc_uart_tx:int = 12
pc_uart_rx:int = 13

####################

print("Importing modules...")
import time
import machine
from HC12 import HC12

# define LED error sequence
print("Defining LED error sequence...")
led = machine.Pin("LED", machine.Pin.OUT)
led.off() # ensure LED is off while setting up.
def ERROR_SEQ() -> None:
    while True:
        led.on()
        time.sleep(1.0)
        led.off()
        time.sleep(1.0)

# Set up UART interfaces
print("Setting up UART interfaces...")
uart_hc12 = machine.UART(hc12_uart_bus, tx=machine.Pin(hc12_uart_tx), rx=machine.Pin(hc12_uart_rx), baudrate=9600) # the UART interface to the HC-12
uart_pc = machine.UART(pc_uart_bus, tx=machine.Pin(pc_uart_tx), rx=machine.Pin(pc_uart_rx), baudrate=115200) # the UART interface directly to the PC (through a CP2102 USB to UART adapter)

# define sending transceiver message to PC
print("Defining tran message routine...")
def send_tran_msg(msg:str) -> None:
    """Send a transceiver-level message to the PC via USB, flagged as such. Note, this is NOT for sending the normal payload from the drone to the PC. Instead, this is ONLY for sending transceiver-level communication to the PC; messages that originate from this transceiver itself, not the drone (not passing along a message from the drone)."""
    ToSend:str = "TRAN" + msg + "\r\n" # "TRAN" means it is a message from the transceiver... not something we are passing along from the quadcopter
    uart_pc.write(ToSend.encode())

# Send TRAN message to confirm online
print("Sending 'online' message...")
send_tran_msg("online")

# set up HC-12
print("Setting up HC12 interface...")
hc12 = HC12(uart_hc12, hc12_set)

# pulse HC-12
print("HC-12 pulse phase.")
pulsed:bool = False
for _ in range(5): # attempts
    if not pulsed:
        time.sleep(0.25)
        print("Pulsing now...")
        pulsed = hc12.pulse
if not pulsed:
    print("HC-12 did not pulse!")
    send_tran_msg("HC-12 not confirmed to be connected! Unable to establish communications.")
    ERROR_SEQ()
print("HC-12 pulsed successfully!")

# Set up operating mode of HC12
print("Configuring HC-12 operating mode...")
time.sleep(0.5)
try:
    hc12.mode = 3 # Set to FU3 (default), general-purpose mode
except Exception as ex:
    send_tran_msg("Failure while setting HC-12 operating mode to FU3! Failing. Msg: " + str(ex))
    ERROR_SEQ()

# Configure the HC-12: channel
print("Configuring HC-12 channel...")
time.sleep(0.5)
try:
    hc12.channel = 2
except Exception as ex:
    send_tran_msg("HC-12 channel setting to 1 unsuccesful. Failing. Msg: " + str(ex))
    ERROR_SEQ()

# Configure the HC-12: Transmit power
print("Configuring HC-12 transmit power...")
time.sleep(0.5)
try:
    hc12.power = 8
except Exception as ex:
    send_tran_msg("HC-12 transmit power set failed! Failing. Msg: " + str(ex))
    ERROR_SEQ()

# declare buffer of receied bytes
print("Establishing rx buffers...")
rxBuffer_fromPC:bytearray = bytearray()       # buffer of all bytes received from PC
rxBuffer_fromHC12:bytearray = bytearray()     # butfer for bytes received from quadcopter via HC-12

# infinite respond loop
print("--- NOW OPERATING ---")
led.on() # turn on LED light
try:
    while True:

        # Collect data from PC
        BytesAvailable:int = uart_pc.any()
        if BytesAvailable > 0:
            rxBuffer_fromPC.extend(uart_pc.read(BytesAvailable))

        # if we have any new lines worth working on (separator/terminator), handle those now
        while "\r\n".encode() in rxBuffer_fromPC:

            # get the line
            loc:int = rxBuffer_fromPC.find("\r\n".encode())
            ThisLine:bytes = rxBuffer_fromPC[0:loc+2] # include the \r\n at the end (why we +2)
            rxBuffer_fromPC = rxBuffer_fromPC[loc+2:] # remove the line

            # Handle the line
            if ThisLine.startswith("TRAN".encode()):
                if ThisLine == "TRANPING\r\n".encode():
                    send_tran_msg("PONG")
                elif ThisLine == "TRANSTATUS?\r\n".encode():
                    send_tran_msg(str(hc12.status)) # hc12.status includes the mode, channel, and power, i.e. "{'mode': 3, 'channel': 1, 'power': 8}"
                else: # unknown TRAN message
                    send_tran_msg("?")
            else: # it is not a TRAN message, so pass it along to the HC-12 to send it to the quadcopter
                hc12.send(ThisLine) # send all the data. Including the \r\n at the end!

        # check if we have received data from the HC-12 (something from the drone!) that must be passed along to the PC
        newdata:bytes = hc12.receive() # receive new data. hc12.receive returns b'' (empty bytes) if there is nothing new to be had. Note: I know it can be tempting here just to append hc12.receive() to the buffer every time, and that is what I originally had. However, this is very performanced-prohibitive and results in memory being used up after only a few thousand cycles because each time this happens, a new bytes object has to be made.
        if len(newdata) > 0:
            rxBuffer_fromHC12.extend(newdata) # append any received bytes. May be more efficient to use bytearray here and "extend" what is being received
            while "\r\n".encode() in rxBuffer_fromHC12: # if we have at least one full line

                # get the line
                loc:int = rxBuffer_fromHC12.find("\r\n".encode())
                ThisLine:bytes = rxBuffer_fromHC12[0:loc+2] # include the \r\n at the end (why we +2)
                rxBuffer_fromHC12 = rxBuffer_fromHC12[loc+2:] # remove the line

                # send the line to the PC (including the "\r\n"!)
                uart_pc.write(ThisLine)
        
        # wait
        time.sleep(0.01)
except Exception as ex:

    msg:str = "FATAL ERROR IN TRANSCEIVER: " + str(ex)

    # send to PC
    send_tran_msg(msg)

    # save the error to a file
    f = open("errors.txt", "a")
    f.write(msg + "\n\n")
    f.close()

    ERROR_SEQ()
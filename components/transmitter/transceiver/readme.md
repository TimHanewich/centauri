# Transceiver Platform
![transceiver](https://i.imgur.com/fCdsxCp.jpeg)

The transceiver platform is a USB‑connected support device that bridges the PC running the transmitter program with the quadcopter. Since the PC itself does not include an HC‑12 radio transceiver, this external module provides the necessary hardware to transmit and receive flight data. Communication flows through USB to the platform, which then interfaces with the HC‑12 for wireless exchange with the drone.

The platform uses the [Centauri Transmitter Carrier Board](https://fullstackflight.com/shop/#transmitter) to connect and organize its electronic components:
- **Transmitter Carrier Board** - connects and organizes the electronic components.
- **100 µF capacitor, 0.1 µF capacitor, and ferrite bead** - soldered to the carrier board.
- **433 MHz antenna and u.FL-to-SMA cable** - connect to the HC-12 for radio communication.
- **3D-printed frame and antenna mount** - hold the carrier board and antenna.
- **HC‑12 radio transceiver** - handles wireless communication, sending commands to the quadcopter and receiving telemetry back.  
- **Raspberry Pi Pico** - brokers data transfer between the PC and the HC‑12, while also providing lightweight meta‑telemetry to confirm the transceiver’s operational status.  
- **[CP2102 USB to UART module](https://a.co/d/4rJMLjy)** - connects directly to the PC via USB, enabling serial communication with the Raspberry Pi Pico.  

## 3D-Printed Base
The 3D‑printed frame holds the Transmitter Carrier Board and includes a mount for the antenna. Download the design [from Thingiverse](https://www.thingiverse.com/thing:7452527).
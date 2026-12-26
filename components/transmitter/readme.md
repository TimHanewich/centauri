# The Centauri Transmitter: How the Pilot Controls the Drone!
![transmitter](https://i.imgur.com/fCdsxCp.jpeg)

Flying the Centauri quadcopter requires a dedicated control interface - and just like the frame itself, the controller system is fully custom‑built. It combines familiar hardware with custom software and radio communication to deliver real‑time responsiveness.

![using transmitter](https://i.imgur.com/cSDDBMY.gif)

**Build Guide**: For a step-by-step walkthrough of building and setting up the transmitter, see the [Centauri Transmitter Build Guide](https://fullstackflight.com/posts/transmitter-build-guide/).

**Kit**: Explore the [Centauri Transmitter Kit](https://fullstackflight.com/shop/#kits) for the electronics and hardware to build the transceiver platform. Check the shop for included items and availability.

## How it Works
![how it works](https://i.imgur.com/TozB5ir.png)

The all-up transmitter three key components working together to transmit and receive flight data:
- [**Transceiver Platform**](./transceiver/): A USB‑connected microcontroller paired with an HC‑12 radio module acts as the communication bridge between the PC and the quadcopter, enabling bidirectional data exchange over wireless signals. 
- [**Python Program**](./PC/): Running on the PC, this program reads the controller inputs, converts them into structured data packets, and transmits them to the quadcopter. It also performs additional tasks, which are explained in later sections.  
- **Xbox Controller**: An Xbox Series X/S controller (connected via USB to a PC) provides the pilot's input.  
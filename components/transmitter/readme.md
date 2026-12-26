# The Centauri Transmitter: How the Pilot Controls the Drone!
![transmitter](https://i.imgur.com/fCdsxCp.jpeg)

Flying the Centauri quadcopter requires a dedicated control interface - and just like the frame itself, the controller system is fully custom‑built. It combines familiar hardware with custom software and radio communication to deliver real‑time responsiveness.

![using transmitter](https://i.imgur.com/cSDDBMY.gif)

## How it Works
The all-up transmitter three key components working together to transmit and receive flight data. All three components are depicted below:

![how it works](https://i.imgur.com/TozB5ir.png)

- [**Transceiver Platform**](./transceiver/): A USB‑connected microcontroller paired with an HC‑12 radio module acts as the communication bridge between the PC and the quadcopter, enabling bidirectional data exchange over wireless signals. 
- [**Python Program**](./PC/): Running on the PC, this program reads the controller inputs, converts them into structured data packets, and transmits them to the quadcopter. It also performs additional tasks, which are explained in later sections.  
- **Xbox Controller**: An Xbox Series X/S controller (connected via USB to a PC) provides the pilot's input.  
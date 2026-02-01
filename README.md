#  Arduino Air Guitar 

**A Python powered Air Guitar that uses an Arduino + MPU6050 to trigger real guitar chord recordings.**

Unlike simple "beeping" synthesizers, this project uses a Python script (`pygame`) to play high-quality `.wav` audio samples. It tracks your wrist angle to select chords and your hand acceleration to "strum" them.
![air_guitar](images/air_guitar.jpeg)

##  Features
* **Real Audio Samples:** Plays actual `.wav` recordings of chords (Em, C, G, D, A).
* **Polyphonic Mixing:** Uses `pygame.mixer` to allow chords to ring out and overlap naturally.
* **Smart Strumming:** Filters out small movements (`MIN_STRUM_FORCE = 300`) to prevent accidental noise.
* **Auto Calibration:** Automatically finds your hand's "Zero" position on startup.

---

##  Hardware Requirements
1.  **Arduino Board** (Uno, Nano, or Mega)
2.  **MPU6050** Accelerometer/Gyroscope Sensor
3.  **USB Cable** (to connect Arduino to PC)
4.  **4 Jumper Wires**

###  Wiring (MPU6050 -> Arduino)
| MPU6050 Pin | Arduino Uno/Nano Pin |
| :--- | :--- |
| **VCC** | 5V |
| **GND** | GND |
| **SCL** | A5 |
| **SDA** | A4 |

---

![mpu6050](images/mpu6050_source_code.jpeg)


##  Software Setup

### 1. Python Dependencies
This script uses `pygame` for audio and `pyserial` for communication. Install them via terminal:

```bash
pip install pygame pyserial

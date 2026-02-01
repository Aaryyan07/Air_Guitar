import serial
import time
import pygame
import sys


SERIAL_PORT = 'COM7' 
BAUD_RATE = 115200


MIN_STRUM_FORCE = 300 


pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
pygame.mixer.set_num_channels(16) # Allow 16 sounds to ring at once


sounds = {}
try:
    print("Loading guitar sounds...")
    sounds["Em"] = pygame.mixer.Sound("Em.wav")
    sounds["C"]  = pygame.mixer.Sound("C.wav")
    sounds["G"]  = pygame.mixer.Sound("G.wav")
    sounds["D"]  = pygame.mixer.Sound("D.wav")
    sounds["A"]  = pygame.mixer.Sound("A.wav")
   
    for s in sounds.values(): s.set_volume(1.0)
    print(" Sounds loaded! Real Guitar Mode ON.")
except Exception as e:
    print("\n ERROR: Could not load sound files!")
    print(f"Details: {e}")
    print("Make sure you have 'G.wav', 'C.wav', etc. in this folder.")
    sys.exit()


CHORD_ZONES = [
    (-90, "Em"), # Wrist twisted far Left
    (-30, "C"),  # Wrist tilted Left
    (-10, "G"),  # Wrist Neutral (Center)
    (15,  "D"),  # Wrist tilted Right
    (40,  "A")   # Wrist twisted far Right
]

def get_chord_from_angle(angle):
    
    selected_chord = "G" 
    for threshold, chord in CHORD_ZONES:
        if angle > threshold:
            selected_chord = chord
    return selected_chord

def calibrate_sensor(ser):
    print("\n HOLD STILL for 3 seconds to calibrate...")
    time.sleep(1)
    readings = []
    start = time.time()
    while time.time() - start < 2.0:
        if ser.in_waiting:
            try:
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                if ":" in line:
                    r, _ = line.split(":")
                    readings.append(float(r))
            except: pass
    if not readings: return 0.0
    offset = sum(readings) / len(readings)
    print(f" Calibrated! Zero point: {offset:.1f}\n")
    return offset


def main():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.05)
        time.sleep(2) 
    except:
        print(f" Could not connect to {SERIAL_PORT}. Check your cable/port!")
        return

    offset = calibrate_sensor(ser)
    print(" READY TO ROCK! Strum the air!")
    
    last_strum_time = 0
    current_chord_name = "G"

    try:
        while True:
            if ser.in_waiting:
                try:
                    
                    line = ser.readline().decode('utf-8', errors='ignore').strip()
                    
                    if ":" in line:
                       
                        r_str, f_str = line.split(":")
                        angle = float(r_str) - offset
                        force = int(f_str)

                       
                        current_chord_name = get_chord_from_angle(angle)

                        
                        if force > MIN_STRUM_FORCE:
                            
                            if time.time() - last_strum_time > 0.2:
                                
                                
                                sounds[current_chord_name].play()
                                
                                print(f" Strummed: {current_chord_name} Major")
                                last_strum_time = time.time()
                                
                        
                        
                except ValueError:
                    pass
            else:
                
                time.sleep(0.001)

    except KeyboardInterrupt:
        print("\n Stopping...")
        ser.close()
        pygame.quit()

if __name__ == "__main__":
    main()

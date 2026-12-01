from pynput import keyboard
import serial
import time

# HC 05 Here brother 
try:
    bt = serial.Serial('COM4', 9600, timeout=1)  
    time.sleep(2)
    print("Terhubung ke COM6")
except serial.SerialException:
    print("Gagal membuka COM6. Pastikan Bluetooth HC-05 tersambung dan COM benar.")
    exit()

print("Kontrol Tekan-Tahan Keyboard:")
print("  W = Maju (tahan)")
print("  S = Mundur (tahan)")
print("  A = Belok Kiri (tahan)")
print("  D = Belok Kanan (tahan)")
print("  Z = Kembali ke Manual")
print("  ESC = Keluar")

aktif_keys = set()  

def kirim_perintah(perintah, label=""):
    if bt.is_open:
        bt.write(perintah)
        if label:
            print(f"Kirim: {perintah.decode()} ({label})")


def on_press(key):
    try:
        tombol = key.char.lower()

        if tombol == 'p':
            kirim_perintah(b'P', 'what the hell')
            return

        if tombol not in aktif_keys:
            aktif_keys.add(tombol)

            if tombol == 'w':
                kirim_perintah(b'F', "Maju")
            elif tombol == 's':
                kirim_perintah(b'B', "Mundur")
            elif tombol == 'a':
                kirim_perintah(b'L', "Belok Kiri")
            elif tombol == 'd':
                kirim_perintah(b'R', "Belok Kanan")
            elif tombol == 'z':
                kirim_perintah(b'x', "Kembali ke Manual")

    except AttributeError:
        if key == keyboard.Key.space:
            kirim_perintah(b'S', "Stop")
        elif key == keyboard.Key.esc:
            print("Keluar dari program.")
            return False


def on_release(key):
    try:
        if hasattr(key, 'char') and key.char.lower() in ['w', 'a', 's', 'd']:
            aktif_keys.discard(key.char.lower())
            kirim_perintah(b'S', "Stop (Lepas Tombol)")
    except AttributeError:
        pass  

# Listener Keyboard
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

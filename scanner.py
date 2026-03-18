import socket
import threading 
from datetime import datetime

target = "45.33.32.156"
open_ports = []
lock = threading.Lock()

print("=" * 50)
print(f"Network Port Scanner")
print(f" Target: {target}")
print(f" Scanning: Port 1 - 1024")
print(f" Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"=" * 50 + "\n")

start_time = datetime.now() # records the time the scan started

# dictionary of common ports and their services
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Alt"
}

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        with lock:
            #checks is port is in our dictionary if not labels it as Unkown
            service = common_ports.get(port, "Unknown")
            open_ports.append(port)
            print(f" [OPEN] Port {port:<6} Service: {service}")
    s.close()

threads = []
for port in range(1, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()
    

for t in threads:
    t.join()

end_time = datetime.now()
duration = end_time - start_time

print("\n" + "=" * 50)
print(f"  Scan Complete")
print(f"  Open Ports Found: {len(open_ports)}")
print(f"  Ports:            {sorted(open_ports)}")
print(f"  Duration:         {duration.seconds}.{duration.microseconds // 1000}s")
print("=" * 50)
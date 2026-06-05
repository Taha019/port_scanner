import socket
import sys
import datetime
from datetime import datetime


target_host = '127.0.0.1'
ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 443]

print ('-' * 50)
print(f"scanning target {target_host}")
print(f"Time started: {str(datetime.now())}")
print("-" * 50)

try:
    for port in ports_to_scan:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)

        result = s.connect_ex((target_host, port))

        if result == 0:
            print(f"port {port}: OPEN")
        else:
            print(f"port {port}: CLOSED")

        s.close()

except KeyboardInterrupt:
    print("\nExiting program.")
    sys.exit()

except socket.gaierror:
    print("Hostname could not be resolved.")
    sys.exit()

except socket.error:
    print("Couldn't connect to server.")
    sys.exit()

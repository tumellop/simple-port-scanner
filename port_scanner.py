import socket
import sys
from datetime import datetime

# 1. Define the target (Use localhost/127.0.0.1 for safe local testing)
target = "127.0.0.1"

print("-" * 50)
print(f"Scanning target: {target}")
print(f"Time started: {str(datetime.now())}")
print("-" * 50)

# 2. Define the ports you want to scan (e.g., standard web/system ports)
ports_to_scan = [21, 22, 80, 443, 8080]

try:
    for port in ports_to_scan:
        # AF_INET specifies IPv4, SOCK_STREAM specifies TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a 1-second timeout so the script doesn't hang forever
        s.settimeout(1.0)
        
        # connect_ex returns an error indicator (0 means connection succeeded)
        result = s.connect_ex((target, port))
        
        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: Closed")
            
        s.close()

except KeyboardInterrupt:
    print("\nExiting script.")
    sys.exit()

except socket.gaierror:
    print("\nHostname could not be resolved.")
    sys.exit()

except socket.error:
    print("\nCould not connect to server.")
    sys.exit()

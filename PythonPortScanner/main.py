# PORT SCANNER MAIN

# Establish a connection to a port over the Internet with this package:
import socket
from IPy import IP


# Wrapping the port connection inside a function. This function will do the basic scan
# of the port and indicate if it is open or closed.
def scan_port(ipaddress, port):
    # Use this code to establish a connection to the target machine. Use the try/except
    # block in case a port is not open.
    try:
        # Create the socket object to use the socket package and name it "sock". Also,
        # set a timeout in seconds so the scanner doesn't take a long time.
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        # Use the "sock" object's connect function and insert the target IP and port
        # number.
        sock.connect((ipaddress, port))

        # Notify the user that the port is open if successfully connected.
        print(f'[+] Port {port} Is Open')
    except:
        # Notify the user that the port is closed if connection is unsuccessful.
        print(f'[!] Port {port} Is Closed')


# Prepare variables for the IP address of the target machine and the port to scan.
# Let the user input IP address.
ipaddress = input('[+] Enter Target IP To Scan: ')
# Currently: Scan for a range in ports with one port being 443 as it is most likely open
# in a domain scan to show the tool can find open ports. Call the function "scan_port"
# to scan for each port in the range and output the connection.
for port in range(430, 444):
    scan_port(ipaddress, port)
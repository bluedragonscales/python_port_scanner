# IP AND PORT CHECKING: Check the IP or domain name input by the user of this program.

# Establish a connection to a port over the Internet with this package:
import socket
from IPy import IP


# CHECK IP ADDRESS FUNCTION. If a domain name is used, this will check for the actual
# IP address before using that IP in the "scan_port" function. After finding the
# numbered IP address version it will return it to the main program.
def check_ip(ip_address):
    # Within the try/except block use the IPy library's IP package to test if the IP
    # passed from the user is the digit version of the IP. If so, return it back to the
    # main program process.
    try:
        IP(ip_address)
        return(ip_address)
    except ValueError:
        # If the user inputs a domain name then look up the digit version of the IP
        # and then return it to the main program process.
        return socket.gethostbyname(ip_address)




# SCAN PORT FUNCTION. This function will do the basic scan of the port and indicate
# if it is open or closed.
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
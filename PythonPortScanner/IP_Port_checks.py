# IP AND PORT CHECKING: Check the IP and/or domain name input.

# Establish a connection to a port over the Internet with this library:
import socket
# Check and/or change target to an IP address from a high-level domain name.
from IPy import IP

# This is a list of common ports to be scanned to see if each target has one open.
common_ports = [21, 22, 53, 80, 110, 143, 443, 445, 3389]

# SCAN FUNCTION. Take in the targets of the user's input and issue functionality
# depending on the need.
def scan(target):
    # Save the current target to the variable "converted_ip" after using my created
    # function "check_ip" to change any high-level domain names into their respective
    # IP addresses.
    converted_ip = check_ip(target)
    # Let the user know which target is currently being examined.
    print('\n [>] Scanning Target ' + str(target))

    # Traverse the list "common_ports". For each port in that list, use my created
    # "scan_port" function to scan each port to see if they are open for each target.
    for port in common_ports:
        scan_port(converted_ip, port)


# GET BANNER FUNCTION. If a port is found open, grab banner information to see what
# services are running on that open port and then return it to the "scan_port" function.
def get_banner(sock):
    # print('Inside get_banner function')
    banner = sock.recv(1024)
    return banner.decode('utf-8', errors='ignore').strip()


# CHECK IP ADDRESS FUNCTION. If a domain name is used, this will check for the actual
# IP address before using that IP in the "scan_port" function. After finding the
# numbered IP address version it will return it to the main program process.
def check_ip(ip_address):
    # Within the try/except block use the IPy library's IP package to test if the IP
    # passed from the user is the digit version of the IP. If so, return it back to the
    # main program process.
    try:
        IP(ip_address)
        return(ip_address)
    except ValueError:
        # If the user inputs a high-level domain name, look up the digit version of
        # the IP and return it to the main program process.
        return socket.gethostbyname(ip_address)




# SCAN PORT FUNCTION. This function will do the basic scan of the port and indicate
# if it is open or closed.
def scan_port(ipaddress, port):

    # Use the try/except block to catch all open and all closed ports.
    try:
        # Create a temporary socket object with the socket package and name it "sock".
        # Also, set a timeout in seconds so the scanner doesn't take a long time.
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        # Use the "sock" object's connect function and insert the target IP and port
        # number. The target will be in IP form because of my created "check_ip"
        # function.
        sock.connect((ipaddress, port))

        try:
            # Retrieve the metadata (if possible) to see which services are running on
            # that port.
            # print('Did I get the banner information?')
            banner = get_banner(sock)
            # Notify the user that the port is open if successfully connected and show
            # banner information with it.
            print(f'[+] Port {port} Is Open {banner}')

            # Close the temporary socket object.
            sock.close()
        except:
            # If there is no banner information, just inform the user the port is open.
            print(f'[+] Port {port} Is Open')

            # Close the temporary socket object.
            sock.close()
    except:
        # If unable to connect to the port, inform the user the port is closed.
        print(f'[-] Port {port} Is Closed')
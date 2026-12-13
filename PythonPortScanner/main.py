# PORT SCANNER MAIN

import IP_Port_checks


# Prepare variables for the IP address of the target machine and the port to scan.
# Let the user input IP address and then run it through the "check_ip" function from
# the IP_Port_checks library. Store the returned data in "converted_ip".
ipaddress = input('[+] Enter Target IP To Scan: ')
converted_ip = IP_Port_checks.check_ip(ipaddress)

# Currently: Scan for a range in ports with one port being 443 as it is most likely open
# in a domain scan to show the tool can find open ports. Call the function "scan_port"
# from the IP_Port_checks library to scan for each port in the range and output
# the connection status.
for port in range(440, 444):
    IP_Port_checks.scan_port(converted_ip, port)
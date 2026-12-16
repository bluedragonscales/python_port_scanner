"""
PROGRAM: Simple Python Port Scanner
DESCRIPTION: A port scanner made with the Python language. It will take in targets,
either domain names or IP addresses, that the user specifies and scan each to see which
of some common ports are currently open on that target.
AUTHOR: Kyla Karnoski
VERSION: 12.15.2026v3
"""

import IP_Port_checks


# Let the user input one or multiple targets as domain names or IP addresses and store
# their answer(s) in the variable "targets".
targets = input('[+] Enter Target (for multiple targets, split with ,) IP To Scan: ')

# If there is a comma in the user input, that means there are multiple targets. So we
# will split them with a for loop and the built-in "split" function. With each loop, we
# pass in each singled out target, stripped of all white space with the built-in "split"
# function, to my created "scan" function.
if ',' in targets:
    for ip_address in targets.split(','):
        IP_Port_checks.scan(ip_address.strip(' '))
else:
    # If there were no commas in the user input then there was just one target, and we
    # pass that single target to my created "scan" function.
    IP_Port_checks.scan(targets)
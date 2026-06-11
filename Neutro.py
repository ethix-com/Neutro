import socket
import errno
import time
import random
import os


op_p = 0
fl_p = 0
cl_p = 0
er = 0

# Define ANSI color constants
RED = "\033[31m"
GREEN = "\033[32m"
BLUE = "\033[34m"
RESET = "\033[0m"









def clear_screen():
    # 'nt' means Windows, 'posix' means macOS or Linux
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()

print("")
print("")
print("")
print(f"{GREEN}           dBBBBb  dBBBP  dBP dBP dBBBBBBP dBBBBBb    dBBBBP")
print(f"{GREEN}              dBP                              dBP   dBP.BP ")
print(f"{GREEN}         dBP dBP dBBP   dBP dBP    dBP     dBBBBK   dBP.BP ") 
print(f"{GREEN}        dBP dBP dBP    dBP_dBP    dBP     dBP  BB  dBP.BP   ")
print(f"{GREEN}       dBP dBP dBBBBP dBBBBBP    dBP     dBP  dB' dBBBBP    {RESET}")
print("")
print("")

      
     

def port_checking(ip, ports):

	global op_p, fl_p, cl_p, er
	
# 01. creating a phone named "s" to call for the ip + port
# 02. use Address Family INternET (IPv4, not IPv6)
# 03. use TCP to call, so we can know call got answered, cuts  immediately or not responded

	s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#If the call not answer for 1 sec, just end the call, or we have to wait forever

	s.settimeout(1)

#saying, just dial this no using ip + ports
# 0 means someone picked up, anything else means no answer.

	result = s.connect_ex((ip, ports))
	if result == 0:
		print(f"{GREEN}port {ports} is Open{RESET}")
		op_p = op_p + 1
	elif result == errno.ECONNREFUSED:
		cl_p = cl_p + 1
	elif result == errno.ETIMEDOUT or result == errno.EAGAIN or result == errno.EWOULDBLOCK:
		print(f"{BLUE}port {ports} is Filtered {RESET}")
		fl_p = fl_p + 1
	else:
		print(f"{RED}port {ports} : Err {result}{RED}")
		er = er + 1

	s.close
   
print("")
target = input(f"{GREEN}   IP Address or the Domain: {RED}").strip()
print("")
tim = input(f"{GREEN}   You want to bypass the firewall with delays? (Y/n) \n   *gets longtime for heavy scans : {RED}")
print("")
c_ports = input(f"{GREEN}   Do you want to scan Common Ports? (Y/n): {RED}").strip()
print("")
try:
	ip = socket.gethostbyname(target)
	print("")
	print(f"{GREEN}resolved {BLUE}{target}{GREEN} >>> {BLUE}{ip}{RESET}")
except socket.gaierror:
	print(f"{RED}   Err. Can't Find the IP for {target}{RESET}")
	exit()

if tim == "n" or tim == "N":
	if c_ports == "n" or c_ports == "N":
		port_rng = input(f"{GREEN}   Port Range (22-80) or a port number (80): {RED}").strip()
		if "-" in port_rng:
			start, end = map(int, port_rng.split("-"))
			port = range(start,end + 1)
		else:
			port  = [int(port_rng)]
	
		print (f"{RED}Scanning {GREEN}{ip}{RED} ")
		print("")
		for ports in port:
			port_checking(ip, ports)
	else:
		common = {22, 80, 443, 8080, 21, 25}
		print (f"{RED}Scanning {GREEN}{ip} {RESET}")
		print("")
		for ports in common:
			print(f"{RED}Scanning {GREEN}{ports}{RESET}")
			port_checking(ip, ports)
else:
	if c_ports == "n" or c_ports == "N":
		port_rng = input(f"{GREEN}   Port Range (22-80) or a port number (80): {RED}").strip()
		if "-" in port_rng:
			start, end = map(int, port_rng.split("-"))
			port = range(start,end + 1)
		else:
			port  = [int(port_rng)]
	
		print (f"{RED}Scanning {GREEN}{ip}{RESET} ")
		print("")
		for ports in port:
			time.sleep(random.uniform(3,9))
			port_checking(ip, ports)
	else:
		common = {22, 80, 443, 8080, 21, 25}
		print (f"{RED}Scanning {GREEN}{ip} {RESET}")
		print("")
		for ports in common:
			print(f"{RED}Scanning {GREEN}{ports}{RESET}")
			time.sleep(random.uniform(3,9))
			port_checking(ip, ports)

print("")	
print(f"Open: {op_p}  | Closed: {cl_p}  | Filtered: {fl_p}  | Errors: {er}")
print(f"{GREEN}Scan Completed !{RESET}")
print("")

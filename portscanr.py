# This is my first tool in Python
# Just a network port scanner
# i use socket for the network Connect and lib sys for Facilitating input and use
import sys
import socket
import os as o
from colorama import Fore


font = Fore.RED + "=========================="

# the function for the main scan port
def scan(IP,PORT):

	try:
		# open the socket Connect
		sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		sock.settimeout(0.1)
		rusalt = sock.connect_ex((IP, PORT))
		if rusalt ==0:
			print(Fore.GREEN +  IP,":",PORT)
			sock.close()
	except KeyboardInterrupt:
		exit()

def exit():
	o.system("clear")
	print(Fore.RED,"[!] Exiting ...")
	sys.exit(1)



# if do not enter any thing
if len(sys.argv) ==1:
	IP = input("Enter The IP Taiget : ")
	print(font)
	print("[*] Starting Scan The Targit")
	print("[*] The IP Of Targit Is ",IP)
	print(font)
	for PORT in range(1,65535):
		scan(IP,PORT)

# you can enter ip add in sys num 1
elif len(sys.argv) ==2:
	IP = sys.argv[1]
	print(font)
	print("[*] Starting scan the target")
	print("[*] The ip Targit is " + Fore.GREEN + IP)
	print(font)
	for PORT in range(1,65535):
		scan(IP,PORT)


# i dont know !!!
else:
    print("nooooooooo")

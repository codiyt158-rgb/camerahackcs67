import os
import socket
import time
import sys

# ---------- SOUND ----------
def beep():
    print("\a", end="")

# ---------- LOGO ANIMATION ----------
logo = [
"███████╗██╗  ██╗ █████╗ ██╗  ██╗██╗██╗     ",
"██╔════╝██║  ██║██╔══██╗██║ ██╔╝██║██║     ",
"███████╗███████║███████║█████╔╝ ██║██║     ",
"╚════██║██╔══██║██╔══██║██╔═██╗ ██║██║     ",
"███████║██║  ██║██║  ██║██║  ██╗██║███████╗",
"╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚══════╝",
"",
"        >>> Cyber67 Hacker Toolkit <<<",
"        >>>      Coded by Cyber67   <<<"
]

def animate_logo():
    os.system("clear")
    for line in logo:
        print("\033[92m" + line + "\033[0m")
        beep()
        time.sleep(0.1)
    print()
    time.sleep(1)

# ---------- GET LOCAL IP ----------
def get_my_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

# ---------- PING SCAN ----------
def ping(ip):
    return os.system(f"ping -c 1 -W 1 {ip} > /dev/null 2>&1") == 0

# ---------- PORT CHECK ----------
def check_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)
    try:
        s.connect((ip, port))
        s.close()
        return True
    except:
        return False

# ---------- NORMAL SCAN ----------
def normal_scan():
    my_ip = get_my_ip()
    base_ip = ".".join(my_ip.split(".")[:-1]) + "."
    print(f"\n\033[96m[+] Your IP      : {my_ip}\033[0m")
    print(f"\033[96m[+] Scanning Net : {base_ip}1-254\033[0m\n")

    for i in range(1, 255):
        ip = base_ip + str(i)
        print(f"\033[93m[*] Scanning {ip}\033[0m", end="\r")
        if ping(ip):
            beep()
            print(f"\033[92m[✓] Device Found → {ip}\033[0m")

    print("\n\033[91m[!] Scan Complete\033[0m\n")

# ---------- CAMERA DETECT MODE ----------
def camera_scan():
    my_ip = get_my_ip()
    base_ip = ".".join(my_ip.split(".")[:-1]) + "."
    print(f"\n\033[95m[CAMERA MODE ACTIVATED]\033[0m")
    print(f"\033[96m[+] Network : {base_ip}1-254\033[0m\n")

    for i in range(1, 255):
        ip = base_ip + str(i)
        print(f"\033[93m[*] Checking {ip}\033[0m", end="\r")
        if ping(ip):
            if check_port(ip, 80) or check_port(ip, 554):
                beep()
                print(f"\033[92m[📷] Possible Camera Found → {ip}\033[0m")

    print("\n\033[91m[!] Camera Scan Finished\033[0m\n")

# ---------- MENU ----------
def menu():
    print("\033[94m")
    print(" [1] Normal Network Scan")
    print(" [2] Camera Detect Mode")
    print(" [3] Exit")
    print("\033[0m")

# ---------- MAIN ----------
animate_logo()

while True:
    menu()
    choice = input("\033[93mCyber67@toolkit >> \033[0m")

    if choice == "1":
        normal_scan()
    elif choice == "2":
        camera_scan()
    elif choice == "3":
        print("\033[91m[!] Exiting Cyber67 Toolkit...\033[0m")
        time.sleep(1)
        sys.exit()
    else:
        print("\033[91m[!] Invalid Option!\033[0m")
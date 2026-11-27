import os
import subprocess
import time

def force_clear_console():
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)


def countdown_back2main(second=5):
    for i in range(second,0,-1):
        time.sleep(1)
        print(f"Back to main menu in {i}...")
            
    time.sleep(1)

def enter_clear_console():
    command = "cls" if os.name == "nt" else "clear"
    input("Press Enter to continue...")
    subprocess.run(command, shell=True)

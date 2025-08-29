from colorama import init, Fore, Style
from time import sleep
import random


init(autoreset=True)

colors = [Fore.RED, Fore.LIGHTMAGENTA_EX, Fore.MAGENTA, Fore.WHITE]

lines = [
    ("I wanna da-", 0.08),
    ("I wanna dance in the lights", 0.10),
    ("I wanna ro-", 0.09),
    ("I wanna rock your body", 0.12),
    ("I wanna go", 0.15),
    ("I wanna go for a ride", 0.15),
    ("hope in the music and", 0.07),
    ("Rock your body", 0.08),
    ("Rock that body", 0.08),
    ("come on",0.03), (" come on", 0.03),
    ("rock that body", 0.10),
    ("Rock your body", 0.05),
    ("Rock your body", 0.10),
    ("come on",0.03), ("come on", 0.03),
    ("Rock",0.20),
    (" your", 0.15),
    ("body", 0.10)
]


def printLyrics():
    for text, delay in lines:
        color = random.choice(colors)
        for char in text:
            print(f"{color}{char}", end="", flush=True)
            sleep(delay)
        print()  
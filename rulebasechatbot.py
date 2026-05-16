import random
from  colorama import Fore, init
init(autoreset=True)
places={
    "beach":["Bali","Maldives"],
    "mountains":["Himalayas","Swiss Alps"],
    "city":["Tokyo","Paris"]
}
jokes=[
    "Why Dont The Programmars Travel? Too Many Bugs"
    "Why Was The Laptop Cold? It Left It's Windows Open"
]
print(Fore.CYAN+"Welcome to TravelBot")
while True:
    user=input(Fore.YELLOW+"\nYou:").lower()
    if "recommend" in user:
        choice=input(Fore.GREEN+"beach,mountain,city?").lower()
        if choice in places:
            print(Fore.GREEN+"try visiting "+random.choice(places[choice]))
        else:
            print(Fore.RED+"Sorry not available")
    elif "packing" in user:
        print(Fore.GREEN+"-Pack Light")
        print(Fore.GREEN+"-Carry Chargers") 
        print(Fore.GREEN+"-Check Weather")
    elif "joke" in user:
        print(Fore.MAGENTA+random.choice(jokes))
    elif "help" in user:
        print(Fore.CYAN+"Commands: recommend,packing,joke,exit") 
    elif "exit" in user:
        print(Fore.GREEN+"GoodBye, Safe Travels!!")
        break
    else:
        print(Fore.RED+"I Didnt Understand")
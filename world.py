from colorama import Fore
from helper import display


def show_location(player, location):
    display(f"\n--- {location['name']} ---", Fore.YELLOW)
    display(location["description"])
    display(f"Exits: {', '.join(location['exits'].keys())}", Fore.BLACK)

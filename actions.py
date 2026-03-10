from colorama import Fore
from helper import display
from rolls import get_random_loot
from data_loader import locations


def build_action_options(location):
    options = list(location["exits"].keys())  # e.g. ["north", "south"]
    options.append("chest")
    return options


def handle_action(player, location, action):
    if action == "chest":
        open_chest(player)
        return location  # stay in same location
    elif action in location["exits"]:
        new_location_key = location["exits"][action]  # e.g. "forest"
        new_location = locations[new_location_key]  # look up the full location data
        display(f"\nYou travel {action}...", Fore.YELLOW)
        return new_location  # game loop receives the new location
    else:
        display("You can't go that way.", Fore.RED)
        return location  # stay in same location


def open_chest(player):
    display("\nYou open the chest...")
    loot = get_random_loot()
    player.inventory.append(loot)
    display(f"You found a {loot['name']}!", Fore.GREEN)

from colorama import Fore
from helper import display, get_input
from rolls import get_random_loot
from data_loader import locations
import random


def build_action_options(location):
    """Only movement options based on available exits."""
    return list(location["exits"].keys())


def spawn_chest():
    """30% chance of a chest spawning."""
    return random.random() < 0.30


def spawn_enemy():
    """30% chance of an enemy spawning."""
    return random.random() < 0.30


# TODO: add more complex spawn logic later (e.g. based on location type)


def first_spawn(player, location):
    """Handles the initial spawn, always has a chest."""
    display(f"\nYou find yourself in {location['description'].lower()}", Fore.YELLOW)
    display(f"Exits: {', '.join(location['exits'].keys())}", Fore.BLACK)
    display("\nYou spot a chest nearby!", Fore.YELLOW)
    action = get_input("Open chest or move? [chest/move]: ", ["chest", "move"])
    if action == "chest":
        open_chest(player)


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

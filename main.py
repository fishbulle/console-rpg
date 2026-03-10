from colorama import Fore
from helper import display, get_input
from character import character_creation
from rolls import get_random_location, get_random_enemy
from actions import (
    build_action_options,
    handle_action,
    spawn_chest,
    spawn_enemy,
    first_spawn,
)
from world import show_location


def game_loop(player):
    location = get_random_location()

    # Handle first spawn separately
    first_spawn(player, location)

    while True:
        show_location(player, location)
        options = build_action_options(location)

        # Randomly decide what's in this location
        has_chest = spawn_chest()
        has_enemy = spawn_enemy()

        if has_enemy:
            display(f"\nA {get_random_enemy()['name']} appears!", Fore.RED)
            # TODO: hook into combat here later

        if has_chest:
            display("\nYou spot a chest!", Fore.YELLOW)
            options.append("chest")

        options.append("quit")  # ← always available

        display("\nWhat will you do?", Fore.CYAN)
        for option in options:
            display(f"  - {option}")

        action = get_input("\n> ", options)

        if action == "quit":
            confirm = get_input(
                "Are you sure you want to quit? [yes/no]: ", ["yes", "no"]
            )
            if confirm == "yes":
                display("\nFarewell, adventurer!", Fore.YELLOW)
                break
            else:
                continue  # back to action selection

        location = handle_action(player, location, action)


def main():
    player = character_creation()
    game_loop(player)


if __name__ == "__main__":
    main()

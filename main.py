from colorama import Fore
from helper import display, get_input
from character import character_creation
from rolls import get_random_location
from actions import build_action_options, handle_action
from world import show_location


def game_loop(player):
    location = get_random_location()

    while True:
        show_location(player, location)
        options = build_action_options(location)

        display("\nWhat will you do?", Fore.CYAN)
        for option in options:
            display(f"  - {option}")

        action = get_input("\n> ", options)
        location = handle_action(player, location, action)


def main():
    player = character_creation()
    game_loop(player)


if __name__ == "__main__":
    main()

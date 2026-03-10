from colorama import Fore
from helper import display, get_input
from player import Player

RACES = ["human", "elf", "dwarf", "orc"]
CLASSES = ["warrior", "mage", "rogue", "ranger"]


def select_name():
    display("\n=== Welcome to Emberveil ===\n", Fore.YELLOW)
    name = input("Enter your character's name: ").strip()
    return name


def select_race():
    display("\nChoose your race:", Fore.CYAN)
    for i, race in enumerate(RACES, 1):
        display(f"  {i}. {race.capitalize()}")
    choice = get_input("Enter number: ", [str(i) for i in range(1, len(RACES) + 1)])
    return RACES[int(choice) - 1]


def select_class():
    display("\nChoose your class:", Fore.CYAN)
    for i, char_class in enumerate(CLASSES, 1):
        display(f"  {i}. {char_class.capitalize()}")
    choice = get_input("Enter number: ", [str(i) for i in range(1, len(CLASSES) + 1)])
    return CLASSES[int(choice) - 1]


def character_creation():
    name = select_name()
    race = select_race()
    char_class = select_class()
    player = Player(name, race, char_class)
    display(
        f"\nWelcome, {name} the {race.capitalize()} {char_class.capitalize()}!",
        Fore.MAGENTA,
    )
    return player

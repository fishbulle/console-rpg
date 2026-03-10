import random
from colorama import Fore
from helper import display
from data_loader import locations, enemies, items


def roll_d20():
    return random.randint(1, 20)


def check_critical_hit():
    if random.random() < 0.30:
        display("Critical hit!", Fore.YELLOW)


def get_random_location():
    return random.choice(list(locations.values()))


def get_random_loot():
    return random.choice(list(items.values()))


def get_random_enemy_encounter():
    return random.choice(list(enemies.values()))


# Shuffle (e.g. randomize a deck of event cards)
def shuffle_deck():
    deck = ["Event 1", "Event 2", "Event 3", "Event 4"]
    random.shuffle(deck)
    return deck

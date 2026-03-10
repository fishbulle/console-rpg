from colorama import Fore
from helper import display


class Player:
    def __init__(
        self,
        name,
        race,
        char_class,
        hp=100,
        max_hp=100,
        mana=50,
        max_mana=50,
        attack=10,
        defense=5,
    ):
        self.name = name
        self.race = race
        self.char_class = char_class
        self.hp = hp
        self.max_hp = max_hp
        self.mana = mana
        self.max_mana = max_mana
        self.attack = attack
        self.defense = defense
        self.inventory = []  # ← loot lives here

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        self.hp = max(self.hp - amount, 0)

    # Healing
    def heal(self, amount):
        self.hp = min(self.hp + amount, self.max_hp)

    def use_mana(self, amount):
        self.mana = max(self.mana - amount, 0)

    # Capping mana after using a spell
    def restore_mana(self, amount):
        self.mana = min(self.mana + amount, self.max_mana)

    # Inventory management
    def add_item(self, item):
        self.inventory.append(item)

    def remove_item(self, item):
        self.inventory.remove(item)

    def show_inventory(self):
        if not self.inventory:
            display("Your inventory is empty.")
        else:
            for item in self.inventory:
                display(f"  - {item['name']}")

    # Displaying health bar
    def show_stats(self):
        display(
            f"HP: {self.hp}/{self.max_hp} | Mana: {self.mana}/{self.max_mana} | Attack: {self.attack} | Defense: {self.defense}",
            Fore.CYAN,
        )

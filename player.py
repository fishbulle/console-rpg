from colorama import Fore

from utils import display
from data_loader import rooms, enemies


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

    def is_alive(self):
        return self.hp > 0

    # Healing
    def heal(self, amount):
        self.hp = min(self.hp + amount, self.max_hp)

    # Capping mana after using a spell
    def restore_mana(self, amount):
        self.mana = min(self.mana + amount, self.max_mana)

    # Displaying health bar
    def show_stats(self):
        display(
            f"HP: {self.hp}/{self.max_hp} | Mana: {self.mana}/{self.max_mana} | Attack: {self.attack} | Defense: {self.defense}",
            Fore.CYAN,
        )


aelin = Player("Aelin", "Elf", "Rogue")

display(
    f"Player created: {aelin.name}, the {aelin.race} {aelin.char_class}",
    Fore.LIGHTMAGENTA_EX,
)
aelin.show_stats()

current_room = rooms["forest"]
print(current_room["description"])
current_enemy = enemies["goblin"]
display(f"A wild {current_enemy['name']} appears!", Fore.RED)

from spell import spell
from item import item
from Character import Character
from db import db 
from db import monstersdb
from weapon import Weapon
from Monsters import ork
import os 
import random







 



db = db()
#Weapons
sword = Weapon("Iron Sword", 20, "Melee")
axe = Weapon("Battle Axe", 30, "Melee")
dagger = Weapon("Dagger", 12, "Melee")
staff = Weapon("Magic Staff", 10, "Magic")
hammer = Weapon("War Hammer", 35, "Melee")

#Spells
fireball = spell("Fireball", 25, 20, "Damage")
icebolt = spell("Ice Bolt", 15, 10, "Damage")
lightning = spell("Lightning", 40, 35, "Damage")

heal = spell("Heal", 20, 15, "Heal")
bigheal = spell("Greater Heal", 50, 40, "Heal")

#Items
potion = item(1, "Health Potion", "Restore 25 HP")
big_potion = item(2, "Greater Potion", "Restore 50 HP")

mana_potion = item(3, "Mana Potion", "Restore 30 MP")

bomb = item(4, "Bomb", "Deal 40 Damage")

shield_scroll = item(5, "Shield Scroll", "Reduce next attack damage")


#Heros
warrior = Character(
    "Arthas",
    "Human",
    "Warrior",
    120,
    30,
    sword
)

mage = Character(
    "Merlin",
    "Human",
    "Mage",
    80,
    150,
    staff
)

rogue = Character(
    "Valeera",
    "Elf",
    "Rogue",
    90,
    60,
    dagger
)

#Monsters
goblin = ork(
    "Goblin",
    "Goblin",
    "Monster",
    50,
    0,
    dagger
)

orc_warrior = ork(
    "Orc Warrior",
    "Orc",
    "Monster",
    120,
    20,
    axe
)

orc_chief = ork(
    "Orc Chief",
    "Orc",
    "Boss",
    250,
    50,
    hammer
)

monstersdb = monstersdb()
for i in [goblin, orc_warrior, orc_chief]:
    monstersdb.Save_Monster(i)




for player in [warrior, mage, rogue]:
    db.Save_Player(player)


#pool
monster_pool = [
    goblin,
    orc_warrior,
    orc_chief
]


def cls():
    import os
    os.system("cls" if os.name == "nt" else "clear")



# Choose Hero
print("=== Choose Your Hero ===")

for index, player in enumerate(db.db):
    print(f"{index + 1}. {player.Name}")

choice = int(input("Choose Hero: "))

hero = db.db[choice - 1]

print(f"\nYou selected {hero.Name}")
input("Press Enter To Start Adventure...")
cls()
# Random Monster
monster = random.choice(monstersdb.Monstersxe)

print(f"\nWhile walking in the forest... And Found Starting Kit")
#add Starting Spells
mage.add_spell(fireball)
mage.add_spell(heal)
mage.add_spell(lightning)

rogue.add_spell(icebolt)

#add Starting Item
warrior.add_item(potion, 3)

mage.add_item(potion, 2)
mage.add_item(mana_potion, 3)

rogue.add_item(potion, 2)
rogue.add_item(bomb, 1)

print(f"A Wild {monster.Name} Appears!")
input("Press Enter To Continue...")
cls()
# Battle Loop
while True:

    print("\n" + "=" * 40)
    print(f"{hero.Name} HP: {hero._hp}")
    print(f"{monster.Name} HP: {monster._hp}")
    print("=" * 40)

    # Check Win / Lose
    if hero._hp <= 0:
        print("YOU DIED")
        break

    if monster._hp <= 0:
        print("YOU WIN")
        break

    print("\n1. Attack")
    print("2. Use Spell")
    print("3. Use Item")
    print("4. Show Inventory")
    print("5. Show Spells")
    print("6. Run Away")

    option = input("\nChoose: ")

    # PLAYER TURN

    if option == "1":
        cls()

        hero.attack(monster)

    elif option == "2":
        cls()

        hero.Show_Spells()

        spell_name = input("Spell Name: ")

        for spell in hero.spellDB:

            if spell.name.lower() == spell_name.lower():

                hero.use_spell(monster, spell)

                break

    elif option == "3":
        cls()

        hero.show_inventory()

        item_name = input("Item Name: ")

        for item in hero.inventory:

            if item.name.lower() == item_name.lower():

                hero.use_item(item, hero)

                break

    elif option == "4":
        cls()

        hero.show_inventory()

        input("Press Enter...")
        cls()

        continue

    elif option == "5":
        cls()
        hero.Show_Spells()

        input("Press Enter...")
        cls()
        continue

    elif option == "6":
        cls()
        print("Trying To Run...")

        chance = random.randint(1, 100)

        if hero._hp <= 50:

            if chance <= 90:
                print("The Monster Caught You!")
                print("YOU DIED")
                break

            else:
                print("You Escaped...")
                print("But You Are No Hero...")
                break

        else:

            if chance <= 50:
                print("You Escaped...")
                print("But You Are No Hero...")
                break

            else:
                print("The Monster Caught You!")

    else:

        print("Invalid Choice")
        continue

    # MONSTER TURN

    if monster._hp > 0:

        print(f"\n{monster.Name}'s Turn!")

        action = random.randint(1, 2)

        if action == 1:

            monster.attack(hero)

        else:

            print(f"{monster.Name} Is Watching You...")
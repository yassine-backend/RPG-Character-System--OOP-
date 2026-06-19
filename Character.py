
class Character():
    def __init__(self , Name ,Race , Class , hp , mp ,weapon):
        self.Name = Name
        self.Race = Race
        self.Class = Class
        self._hp = hp
        self.mp = mp
        self.weapon = weapon
        self.spellDB = []
        self.inventory = []
    #Stats
    def Show_Players(self):
        print(f"Name : {self.Name}\nRace : {self.Race}\nClass:{self.Class}\nHP:{self._hp}\nMP:{self.mp}\nWeapon:{self.weapon}")
    #Combat System
    def heal(self, amount):
        self._hp += amount
        if self._hp >= 100:
            self._hp = 100
            return

    def attack(self , Enemy):
        if Enemy._hp <=0:
            Enemy._hp = 0
            print("He is Alrady Dead!!")
            return
        Enemy._hp -= self.weapon.Damage
        print(f"{self.Name} attacks with {self.weapon.Name} and deal {self.weapon.Damage} Damage")
        if Enemy._hp <= 0:
            print(f"{Enemy.Name} has been defeated!")
            Enemy._hp = 0
    #Magic System
    def use_spell(self , target , spelltype):
        if target._hp <=0:
            target._hp = 0
            print("Target is Alrady Dead!!")
            return
        if spelltype in self.spellDB:
            if self.mp >= spelltype.cost:
                self.mp -= spelltype.cost
                print(f"{spelltype.cost} MP Consumed")
                print(f"{self.Name} use Spell {spelltype.effect} to {target.Name}")
                print(f"Remaining MP: {self.mp}")
                if spelltype.effect == "Heal":
                    if target._hp >=100:
                        target._hp =100
                        print(f"{self.Name} Cant Heal No More Reach Max HP")
                        return
                    target._hp += spelltype.power
                    if target._hp >=100:
                        target._hp =100
                        return
                if spelltype.effect == "Damage":
                    target._hp -= spelltype.power 
                    print(f"{target.Name} takes {spelltype.power } damage.")
                    print(f"{target.Name} Has {target._hp} left")    
            
            else:
                print(f"{self.Name} Try To use {spelltype.effect} But He dont Have Mana to Do that")
                return
        else:
            print(f"You Dont Have {spelltype.name} Spell")   
        if target._hp <= 0:
            print(f"{target.Name} has been defeated!")
            target._hp = 0        

    def Show_Spells(self):
        print("YOU Have Those Spell:\n")
        for i in self.spellDB:
            print(i)

    def add_spell(self , spells):
        self.spellDB.append(spells)
        print(f"spell {spells.name} Added to {self.Name}")
   #Inventory System
    def add_item(self , item , quanto):
        self.quanto = quanto
        for i in range(quanto):
            self.inventory.append(item)
        print(f"Item '{item.name}' Added to {self.Name}")
        print(f"{item.des}")

    def show_inventory(self):
        count = {}
        print(f"Inventory:")
        for i in self.inventory:
            if i not in count:
                count[i] = 1
            elif i in count:
                count[i]  +=1

        for i in count:
            print(f"x{count[i]} {i}")
    
    def remove_item(self , item):
        self.inventory.remove(item)

    def use_item(self , item ,target):
        if item in self.inventory:
            if item.id == 1:
                if not target._hp >=100:  
                    self.remove_item(item)
                    target.heal(25)
                    print(f"Heal {target.Name} +25 so his hp become : {target._hp}")
                    return      
                else:
                 print("You HP Reach Max")
                 target.heal(0)
                return
        else: print("Oops you dont have that item")
 
    def __str__(self):
        return str()
 
class Weapon():
    def __init__(self,Name , Damage , Type):
        self.Name = Name
        self.Damage = Damage
        self.Type =Type
    def __str__(self):
        return str(self.Name)
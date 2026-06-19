from Character import Character


# btw i love ork so thats why i make the monsters class to ork :)
class ork(Character):
    def __init__(self, Name, Race, Class, hp, mp, weapon):
        super().__init__(Name, Race, Class, hp, mp, weapon)

    def __str__(self):
        return super().__str__()
    

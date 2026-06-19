from Character import Character

class db():
    def __init__(self):
        self.db = []
        
    
    def Save_Player(self,name):

        self.db.append(name)


class monstersdb():
    def __init__(self):
        self.Monstersxe = []
        
    def Save_Monster(self,namem):
        self.Monstersxe.append(namem)

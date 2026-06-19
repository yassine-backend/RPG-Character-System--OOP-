



class spell():
    def __init__(self , name , power , cost , effect):
        self.name = name
        self.power = power
        self.cost = cost
        self.effect = effect 

    def __str__(self):
        return self.name

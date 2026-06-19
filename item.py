

class item():
    def __init__(self , id , name , des ):
            self.id = id
            self.name = name
            self.des = des
                
    def __str__(self):
        return self.name
        
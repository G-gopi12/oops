class vehicles:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def show(self):
        print(self.name,self.color)
obj1=vehicles("john dheer","green")
obj2=vehicles("eicher","blue")
obj1.show()
class vehicles:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def show(self):
        print(self.name,self.color)
obj=vehicles("john dheer","green")
obj.show()
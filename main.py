class Parrot():
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name,self.age)
    def sing(self):
        print("The parrot is singing")
    def dance(self):
        print("The parrot is dancing")
p=Parrot("blue","10")
print(p.species)
p.display()
p.sing()
p.dance()
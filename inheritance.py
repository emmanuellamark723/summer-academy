class Animal:
    def __init__(self, name):
        self.name = name

    def move(self, direction):
        print(f"{self.name} move {direction}")

        def eat(self, food):
            print(f"{self.name} eats {food}")




class Dog(Animal):
    def __init__(sef, name, breed):
        super().__init__(name)
        self.breed = breed
    def bark (self):
        print(f"{self.name} barks!")



dog1 = Dog("Buddy", "Golden Retriever")



print(dog1.eat("bone"))
    
        
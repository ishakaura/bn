class Parrot:

    def __init__(self, name, color):
        self.name = name
        self.color = color

    def speak(self):
        print(self.name, "says: Hello!")

    def display(self):
        print("Name:", self.name)
        print("Color:", self.color)


parrot1 = Parrot("Mithu", "Green")

parrot1.display()
parrot1.speak()

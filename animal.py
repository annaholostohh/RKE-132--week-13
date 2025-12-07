class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4
    
    def sees(self, other):
        # : "... näeb ..."
        print(f"👀 {self.name} näeb {other.name}.")


class Cat(Animal):
    def __init__(self, cat_name):
        super().__init__(cat_name)
        self.hunger = 0

    def meow(self):
        # : "Mjäu!"
        print(f"{self.name}: Mjäu!")

    def sleep(self):
        # : "... magab..."
        print(f"{self.name} magab...")

        self.hunger = self.hunger + 1

        if self.hunger >= 10:
            # Перевод: "... ärkab näljasena!"
            print(f"{self.name} ärkab näljasena!")
            self.meow()

    def hiss(self):
        # Перевод: "Sisisemine!"
        print(f"{self.name}: Sšššš! (sisiseb)")


    def cat_sees(self, other):
        # 1. Kutsume välja baasmeetodi 
        super().sees(other) 

        # 2. Kontrollime, kas tegemist on koeraga 
        if isinstance(other, Dog):
            self.hiss()   # Kass näeb koera -> sisiseb
        else:
            self.meow()   # Muidu -> mjäub


class Dog(Animal):
    def __init__(self, dog_name):
        super().__init__(dog_name)

    def bark(self):
        # "Auh!"
        print(f"{self.name}: Auh!")

    def wag_the_tail(self):
        # Перевод: "... liputab saba."
        print(f"{self.name} liputab saba.")

    def dog_sees(self, other):
        super().sees(other)

        if isinstance(other, Cat):
            self.bark()          # Koer näeb kassi -> haugub
        else:
            self.wag_the_tail()  # Muidu -> liputab saba
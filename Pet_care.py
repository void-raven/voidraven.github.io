class Animal: 
    def __init__(self, name, hunger, happiness, health, energy, cleanliness):
        self.name = name 
        self.hunger = hunger 
        self.happiness = happiness
        self.health = health 
        self.energy = energy
        self.cleanliness = cleanliness
    # animal sound
    def make_sound(self) -> None:
        print("The animal makes a sound!")    

    def feed(self) -> None: 
        self.hunger -= 20
        print(f"{self.name} has been fed!")

    def play(self) -> None: 
        self.happiness += 20
        print(f"{self.name} is playing and happy!") 

    def health_check(self) -> None:
        if self.health <= 0:
            print(f"{self.name} is sick!")
        else:
            print(f"{self.name} is healthy!")

    def sleep(self) -> None:
        self.energy += 20
        print(f"{self.name} is sleeping and gaining energy!")

    def clean(self) -> None:
        self.cleanliness += 20
        print(f"{self.name} is being cleaned and is cleaner now!")

 
class Raccoon(Animal):
    def __init__(self, name, hunger, happiness, health, energy, cleanliness):
        super().__init__(name, hunger, happiness, health, energy, cleanliness)

    # Raccoon sound
    def make_sound(self) -> None:
        print("Tweet-trrr! Tweet-trrr!")
        

class Penguin(Animal):
    def __init__(self, name, hunger, happiness, health, energy, cleanliness):
        super().__init__(name, hunger, happiness, health, energy, cleanliness)


class PetHotel: 
    def __init__(self):
        self.animals = []


    def add_animal(self, animal):
        self.animals.append(animal)
        print(f"{animal.name} has joined the hotel!")


# Objects
rigby = Raccoon("Rigby", 30, 70, 100, 95, 80)
lolo = Penguin("Lolo", 40, 70, 50, 85, 95)


# Hotel 
class PetHotel:
    def __init__(self):
        self.animal = [ ]
        self.coins = 100

    def show_coins(self) -> None:
        print(f"Current coins: {self.coins} Pet Coins")    



    def add_animal(self, animal):
        self.animal.append(animal)
        print(f"{animal.name} has joined the hotel")

    def show_animals(self) -> None:
        for animal in self.animal:
            print(animal.name)

    def __len__(self) -> int:
        return len(self.animal)

    def animal_count(self) -> int:
        return len(self.animal)



# Hotel Test
PetHotel = PetHotel()
PetHotel.add_animal(rigby)
PetHotel.add_animal(lolo)
print("Total animal:", PetHotel.animal_count())
print("Hotel length:", len(PetHotel))

# Coin test
PetHotel.show_coins()

# Animal test 
print(rigby.name)
print(lolo.name)

rigby.make_sound()
lolo.make_sound()

# Feed test
print(rigby.hunger)
rigby.feed()
print(rigby.hunger)

player_name = input("Enter your name: ")
player_age = input("Enter your age:")
player_gender = input("Enter your gender:")
player_activity = input("Enter your activity level (High, Medium, Low)")
player_choice = input("Choose your animal (Raccoon or Penguin)") 


print(f"Welcome Dear {player_name}! You are {player_age} years old and your gender is {player_gender}. Your activity level is {player_activity}. You have chosen a {player_choice} as your pet! Enjoy your time with your pet in the Pet Hotel!")



def choose_animal():
    print("Choose your animal:")
    print("1. Raccoon")
    print("2. Penguin")
    choice = input("Enter the number of your choice:")

    if choice == "1":
        return rigby
    elif choice == "2": 
        return lolo

    else:
        print("Invalid choice. Please choose again.")
        return None 

    # Game loop
    while True:

        print("\n==== Pet Hotel Menu ===")
        print("1. View Pets")
        print("2. Feed Pet")
        print("3. Play with Pet")
        print("4. Clean Pet")
        print("5. Sleep Pet")
        print("6. Health Check")
        print("7. Show Coins")
        print("8. Exit Game")

        choice = input("Choose an option: ")
        if choice == "1":
            hotel.show_animals()

            print("Rigby - Hunger:", rigby.hunger)
            print("Rigby _ Happiness:" , rigby.happiness)
            print("Lolo - Hunger:", lolo.hunger)
            print("Lolo - Happiness.", lolo.happiness)

        elif choice == "2": 
            animal = choose_animal()
            if animal:
                animal.feed()

            elif choice == "3":
                animal = choose_animal()
                if animal:
                    animal.play()

                elif choice == "4":
                    animal = choose_animal()
                    if animal:
                        animal.clean() 

                    elif choice == "5": 
                        animal = choose_animal()
                        if animal:
                            animal.sleep() 

                        elif choice == "6": 
                            animal = choose_animal()
                            if animal:
                                animal.health_check()

                            elif choice == "7":
                                hotel.show_coins()

                            elif choice == "8": 
                                print("Thank you for playing: Byeee!")

                            else: 
                                print("Invalid option! Please try again :)")

    

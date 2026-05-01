Favourtie_Food = []  # initialize empty list

while True: # programme running er jonno
    print("Favourite Foods Manager")
    print("0. Exit")
    print("1. Add foods")
    print("2. Remove foods")
    print("3. View favourite foods")

    choice = input("Enter your option: ") #From taken user input

    if choice == "0":
        print("Thanks for Using Favourite Foods Manager system")
        break

    elif choice == "1":
        food = input("Enter your favourite food name: ")
        Favourtie_Food.append(food)
        print(f"{food} added successfully")

    elif choice == "2":
        food = input("Enter a food name which you want to remove: ")
        if food in Favourtie_Food:
            Favourtie_Food.remove(food)
            print(f"{food} removed successfully")
        else:
            print("Food not found!")

    elif choice == "3":
        if Favourtie_Food:
            print("Your favourite foods:")
            for index, food in enumerate(Favourtie_Food, start=1): #enumerate holo serial number ba index dey 
                print(f"{index}. {food}")
        else:
            print("Food list is empty!")

    else:
        print("Invalid choice!")
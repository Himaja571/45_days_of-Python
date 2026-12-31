print("1. Tea  2. Coffee  3. Juice")
choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Tea: Rs. 15")
    case 2:
        print("Coffee: Rs. 25")
    case 3:
        print("Juice: Rs. 40")
    case _:
        print("Invalid choice")
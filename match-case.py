note = int(input("Gib die Note ein: "))

match note:
    case 1:
        print("Sehr gut!")
    case 2:
        print("Gut!")
    case 3:
        print("Befriedigend.")
    case 4:
        print("Ausreichend.")
    case 5:
        print("Mangelhaft!")
    case _:
        print("Ungenügend!!!")

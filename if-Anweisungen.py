passwort = input("Gib dein Passwort ein: ")

if passwort == "abc123":
    print("Das Passwort ist korrekt!")
else:
    print("Das Passwort ist nicht korrekt!")


note = input("Gib die Note ein: ")

if note == "1":
    print("Sehr gut!")
elif note == "2":
    print("Gut!")
elif note == "3":
    print("Befriedigend.")
elif note == "4":
    print("Ausreichend.")
elif note == "5":
    print("Mangelhaft!")
else:
    print("Ungenügend!!!")

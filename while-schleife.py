x = 25
runde = 1

while x > 0:
    print(f"Runde: {runde}")
    runde += 1
    x -= 1


name = input("Gib einen Namen ein! X zum Abbruch:")
namensliste = []

while name != "X":
    namensliste.append(name)
    print(namensliste)
    name = input("Gib einen Namen ein! X zum Abbruch:")


# Endlosschleifen

# teilnehmerliste = []

# teilnehmer = input("Bitte gib einen Teilnehmer ein (X): ")
# i = 0

# while True:
# teilnehmerliste.append(teilnehmer)
# print(teilnehmer)
# if i == 3:
# break

# print(teilnehmerliste)


teilnehmerliste = []


while (teilnehmer := input("Bitte gib einen Teilnehmer ein (X): ")) != "X":
    teilnehmerliste.append(teilnehmer)

print(teilnehmerliste)

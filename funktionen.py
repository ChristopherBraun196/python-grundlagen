print("Hallo Welt!")  # Nimmt ein String entgegen und zeigt das Ergebnis in der Konsole


def sag_hallo(vorname, nachname):
    print(f"Hallo {vorname}, {nachname}! ")


sag_hallo("Hailie", "Aliya")


def addieren(a, b):
    summe = a + b
    return summe


s = addieren(10, 32)
print(f"Summe: {s}")


# args


def addieren(*summanden):

    print(sum(summanden))


addieren(1, 2, 3)


def lotto_spielen(vorname, nachname, *lottozahlen):
    print(f"Hallo {vorname} {nachname}")
    print(f"Deine Zahlen lauten: {lottozahlen}")


lotto_spielen("Max", "Mustermann", 4, 8, 15, 16, 23, 42)


# kwargs
def kwargs_test(**test):
    print(test)


kwargs_test(a=1, b=2, c=3)


def teilnehmer(vorname, nachname, alter, geschlecht):
    pass

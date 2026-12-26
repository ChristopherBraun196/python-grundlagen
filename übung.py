# Aufgabe 1

# python123          +
# 0815               -
# __python__         +
# Fehler             +
# false              - >> + kleinschreiben ist okay in Python großschreibung geht nicht.
# hallo_welt         +
# True               -
# nicht-richtig      -
# tmp.2              -
# yield              -

# Aufgabe 2

vorname = "Mustermann"
nachname = "Max"

vorname, nachname = nachname, vorname

print(f"Hallo {vorname} {nachname}")

# Hallo Max Mustermann

# Aufgabe 3

a = 42
b = a
c = a
a = 10
b = c

print(a)  # 10
print(b)  # 42
print(c)  # 42

# Aufgabe 4

vorname = "Misa"
nachname = "Amani"
geschlecht = "weiblich"
tag = 22
monat = "September"
jahr = "1998"

print(f"""Mein Name ist {vorname} {nachname}.\nIch bin
{geschlecht} und wurde am {tag}. {monat} {jahr} geboren.""")

# Mein Name ist Misa Amani.
# Ich bin
# weiblich und wurde am 22. September 1998 geboren.

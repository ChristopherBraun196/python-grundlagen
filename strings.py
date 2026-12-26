# Strings solte man immer einheitlich übergeben

test = "Chris"  # entweder mit "" oder ''


"""
Diese Funktion nimmt einen Wert entgegen und verdoppelt ihn.
------------------------------------------------------------
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

"""

# Man nutzt das wenn Programme keine Optische übersicht habt um sich mitzuteilen in den Kommandozeilen.

print(r"""
 _  _     _    _      _      ____     ___     _     ___      ___    ___   _____    ___    ___   _  _     _____  ___    ___   _____  _   _   _  
) () (   )_\  ) |    ) |    / __ \   \   \   )_\   (  _(    )_ _(  (  _( )__ __(  ) __(  )_ _( ) \/ (   )__ __() __(  (  _( )__ __() | ) | ) | 
| -- |  /( )\ | (__  | (__  ))__((   | ) (  /( )\  _) \     _| |_  _) \    | |    | _)   _| |_ |  \ |     | |  | _)   _) \    | |  |_( |_( |_( 
)_()_( )_/ \_()____( )____( \____/   /___/ )_/ \_()____)   )_____()____)   )_(    )___( )_____()_()_(     )_(  )___( )____)   )_(  )_/ )_/ )_/ 
                                                                                                                                               
""")

name = "Chris"
# len() ->  Zeigt die Anzahl der Zeichen, zB.
print(len(name))

# Aus String auslesen [index] man fängt bei 0 an zu zählen (wie im Frontend)
print("Hailie"[4])

print("Hailie"[-3])  # bei einem Minus zählt man von hinten.

n = "Nina"
print(n[3])

testname = "Florian"
print(testname[:3])  # Ausgabe -> Flo
print(testname[3:])  # Ausgabe -> rian

t = "0123456789"
print(t[::2])

x = 42
print(f"Max ist {x} Jahre alt!"[:11])

"""
--------------------------- Übung ---------------------------
"""

# Aufgabe 1

a = "Buchhaltung"
b = "Python ist toll!"

print(a[5])  # -> a
print(b[-1])  # -> !
print(a[:4])  # -> Buch
print(b[11:16])  # -> toll!
print(a[-100:100])  # -> Buchhaltung
print(a[-5])  # -> l
# print(a[-12]) # error
print(a[4:8])  # -> halt

# Aufgabe 1
w = "Maximilian"

print(w[:3])  # Max
print(w[:4])  # Maxi
print(w[3:5])  # im
print(w[4:-2])  # mili
print(w[-3:])  # ian

"""
--------------------------- Strings konkatenierem ---------------------------
"""

x = "Apfel"
y = "Baum"

print(x + y)  # ApfelBaum


a = "Hallo"
b = " "
c = "Python"
d = "! "

print(a + b + c + d)

a = 10
c = 1
print(a - c)

"""
--------------------------- Übung Konkatenieren ---------------------------
"""

a = "Developer"
b = "Akademie"
c = "."
d = "com"

print(a + b)  # DeveloperAkademie
print(a + b + c + d)  # DeveloperAkademie.com
print(a + b - b)  # TypeError: unsupported operand type(s) for -: 'str' and 'str'
print(5 * c)  # .....
# print(3d)  SyntaxError
print(a + d)  # Developercom
print(a + b + d)  # DeveloperAkademiecom
print(d**2)  # TypeError: unsupported operand type(s) for ** or pow(): 'str' and 'int'
print(2 * (c + d))  # .com.com
print(3 * c + 2 * d)  # ...comcom

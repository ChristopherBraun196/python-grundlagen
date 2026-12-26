print(dir(str))  # Hiermit kann man sich alle Methoden anzeigen lassen die es gibt.

"""
                  .   ,     .            ,                 
                  |  /  o   |           '|                 
---   ---   ---   | /   . ,-| ,-. ,-.    | ---   ---   --- 
                  |/    | | | |-' | |    |                 
                  '     ' `-' `-' `-'    '                 
"""

print(
    "Chris".zfill(10)
)  # ist eine Methode: Sie wird mit Punkt am String aufgerufen. Funktionen sind z. B. print() und len()

print(
    "Chris".upper()
)  # Mit den werden alle Buchstaben Großgeschrieben, ignoriert alles was keine Buchstaben sind die werden normal ausgegeben.

print("Chris".lower())  # Schreibt alles klein.

print("chriS".capitalize())  # Schreibt den ersten Buchstaben groß

print(
    "Chris".isupper()
)  # True Fals prüfung prüft ob alle Buchstaben großgeschriben sind

print(
    "chris".islower()
)  # True Fals prüfung prüft ob alle Buchstaben kleingeschrieben sind

print("5555".isnumeric())  # True Fals prüfung prüft ob alles Zahlen sind

print("Chris".isalpha())  # True Fals prüfung prüft ob alles Buchstaben sind


print(
    ["Chris", "Hailie", "Jelka"]
    # print.(Chris;Hailie;Jelka".split(";"))
)  # Erzeugt eine Liste mit einzelnen Einträgen, zwischen den trennungen


"""
                  .   ,     .           ,-.                    
                  |  /  o   |              )                   
---   ---   ---   | /   . ,-| ,-. ,-.     /    ---   ---   --- 
                  |/    | | | |-' | |    /                     
                  '     ' `-' `-' `-'   '--'                   
                                                               
"""

print(
    "Chris\nHailie\nJelka".splitlines()
)  # Wirf alles hintereinander als eigene Werte aus in einer Liste.

print("  Chris und Haile  ".strip())  # Nimmt alle Leerzeichenm am Anfang udn ende raus.

print(
    "  Chris und Haile  ".replace("i", "1")
)  # Nimmt alle Leerzeichenm  aus dem String bzw. tauscht die Buchstaben aus (vorne gesucht, hinten womit es ersetzt werden soll)

print(
    "Chrissss".count("s")
)  # Gibt aus, wieviel von dem Angegebenen Zeichen vorhandne sind.

print(
    "Chris".index("s")
)  # GIbt aus, wo das angegebene Zeichen zum erstenmal auftritt / benutzt wird.


print(
    "Chriis".find("0")
)  # Wirft -1 aus wenn es nicth vorhanden ist. Und die richtige Position wenn eins enthalten ist.

print(
    "p" in "Chris"
)  # Sicht nach einem Buichgstaben oder Wort welches drinne ist (true/False)


r"""
p  q .                                    ,-.  .                     .   ,     .   .         .         
|  | |                                   (   ` |       o             |\ /|     |   |         |         
|  | |-. . . ;-. ,-: ,-. ;-.   ,-, . .    `-.  |-  ;-. . ;-. ,-: --- | V | ,-. |-  |-. ,-. ,-| ,-. ;-. 
|  | | | | | | | | | |-' | |    /  | |   .   ) |   |   | | | | |     |   | |-' |   | | | | | | |-' | | 
`--' `-' `-` ' ' `-| `-' ' '   '-' `-`    `-'  `-' '   ' ' ' `-|     '   ' `-' `-' ' ' `-' `-' `-' ' ' 
                 `-'                                         `-'                                       
"""

r"""
 ,.                  .          , 
/  \      ,-         |         '| 
|--| . .  |  ,-: ,-: |-. ,-.    | 
|  | | |  |- | | | | | | |-'    | 
'  ' `-`  |  `-| `-` `-' `-'    ' 
         -'  `-'                  
"""

passwort1 = "abc123"
passwort2 = "Pass Wort"
passwort3 = "ultr4g3h31m "

print(passwort1.upper())  # ABC123
print(passwort2.lower())  # pass wort
print(passwort3.islower())  # True
print(passwort2.isupper())  # Faöse
print(passwort1.zfill(8))  # 00abc123
print(passwort2.strip())  # Pass Wort
print(len(passwort3))  # 12
print(passwort1.isalpha())  # False
print(passwort1[3:].isnumeric())  # True
print(["a", "b", "c", "d", "e"])  # ['a', 'b', 'c', 'd', 'e']
print(["01.23.45.67.89"])  # ['01.23.45.67.89']
print(passwort2.replace("Pass", "."))  # . Wort
print(passwort3.count("3"))  # 2
print(passwort2.count("s"))  # 2
print(passwort3.find(2 + 2))  # TypeError
print(passwort1.index("4"))  # ValueError


r"""
 ,.                  .         ,-.  
/  \      ,-         |            ) 
|--| . .  |  ,-: ,-: |-. ,-.     /  
|  | | |  |- | | | | | | |-'    /   
'  ' `-`  |  `-| `-` `-' `-'   '--' 
         -'  `-'                    
"""

print("passw0r7".upper())  # PASSW0R7
print("Anime".zfill(11))  # 00000Anime
print("florian".capitalize())  # Florian
print("Kaguya".lower())  # kaguya
print("0123456789"[::-1])  # 9876543210

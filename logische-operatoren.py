# and Operator

# Verknüpft Warheitsinformation

# true and true = true
# true and false = false
# false and true = false
# false and false = false

print(2 < 3 and 3 == 5)  # = True
print(2 < 3 and 3 == 5)  # = false


# Es müssen alle Aussageinformationen true sein, damit sie true zugeordnet werden können.


# or Operator

# true or true = true
# true or false = true
# false or true = true
# false or false = false

print(2 < 3 or 3 == 5)  # = true
print(2 < 3 or 3 != 5)  # = true
# Es können beide Aussagen richtig oder false sein und trotzdem wahr

# ^  (X or) Opoerator (mann darf nicht beides gleichzeitig wählen, man muss sich für eines entscheiden.)

# true ^ true  = false
# true ^ false = true
# false ^ true = true
# false ^ false = false

print((2 < 3) ^ (3 != 5))  # false
print((2 < 3) ^ (3 == 5))  # true
true = 0
false = 1

# 10101 <- Klartext
# 11011 <- Schlüssen (zufäälig generiert )

# _______
# 01110 <- Verschlüsselter Klartext
# 11011
# --------
# 10101


# not Operator

# true wird false
# false wird true

# Reihenfolge
# 1. not a (nicht a)
# 2 a and b (a und b)
# 3 a or b (a oder b)

# ^ ist für die Bitverschlüsselung zustellung und deshalb ein bitweier Operator


print(True or 2 < 3 and False)  # True
print(True and 2 < 3 and False)  # False
print(True and (2 < 3) and False)  # False

print(not (True and (2 < 3) and False))  # True
print(True and not False)  # True


"""
p  q .                                       .           
|  | |                            ,-         |           
|  | |-. . . ;-. ,-: ,-. ,-: . .  |  ,-: ,-: |-. ,-. ;-. 
|  | | | | | | | | | `-. | | | |  |- | | | | | | |-' | | 
`--' `-' `-` ' ' `-| `-' `-` `-`  |  `-| `-` `-' `-' ' ' 
                 `-'             -'  `-'                 """


print(True and False and True or False)  # False
print(not False or not True)  # True
print(True and (False or not False))  # True
print(not (not False ^ True or not False))  # True
print(True and False ^ True and False)  # False

# unterschied der Operatoren ^ und or

# bei ^ ist wenn beides gleich ist false und unterschiedlich true
# bei or ist es entweder oder

print(2 < 3 and not 2 > 5)  # True
print(not True ^ False or 3 == 2 + 1)  # True
print(not not not 2 % 5 == 7 % 5)  # False
print(True and False ^ True and False)  # False
print(True ^ False ^ 0 ^ 1 ^ (2 > 3))  # 0

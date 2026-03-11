import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"


longitud = int(input("Introduce la longitud de la contraseña: "))


contrasena = ""


for i in range(longitud):
    caracter_aleatorio = random.choice(caracteres)
    contrasena += caracter_aleatorio


print("Tu contraseña generada es:", contrasena)

import random

character = "+-/*!&$#?=@abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

longitud = int(input("Ingrese la longitud de la contraseña: "))

contraseña = ""
for _ in range(longitud):
    contraseña += random.choice(character)

print(f"Contraseña generada: {contraseña}")


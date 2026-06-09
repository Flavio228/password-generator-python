
import random

try:
    longitud = int(input("Ingresa la longitud que deba tener tu contraseña: "))

except:
    print("Debes introducir un número.")
    exit()    

if longitud <=0:
    print("Debes introducir una longitud mayor de 0. ")
    exit()

letras = "abcdefghijklmnñopqrstuvwyz"
mayusculas = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
numeros = "0123456789"
simbolos = "!@#$%&"

caracteres = letras + mayusculas + numeros + simbolos
contraseña = ""

for i in range (longitud):
    caracter = random.choice(caracteres)
    contraseña = contraseña + caracter

print(f"Esta es tu contraseña: {contraseña}")


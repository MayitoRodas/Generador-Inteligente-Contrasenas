import random
import string

historial = []

while True:

    print("\n=== GENERADOR INTELIGENTE DE CONTRASEÑAS ===")
    print("1. Generar contraseña")
    print("2. Ver historial")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        longitud = int(input("Ingrese longitud: "))

        caracteres = string.ascii_letters + string.digits + "!@#$%"

        password = ""

        for i in range(longitud):
            password += random.choice(caracteres)

        print("\nContraseña generada:")
        print(password)

        historial.append(password)

        if longitud < 8:
            print("Nivel de seguridad: BAJO")

        elif longitud < 12:
            print("Nivel de seguridad: MEDIO")

        else:
            print("Nivel de seguridad: ALTO")

    elif opcion == "2":

        print("\nHistorial:")
        for p in historial:
            print(p)

    elif opcion == "3":
        break

    else:
        print("Opción incorrecta")

while True:
    num1 = int(input("Ingresa el primer número: "))
    num2 = int(input("Ingresa el segundo número: "))
    num3 = int(input("Ingresa el tercer número: "))

    mayor = max(num1, num2, num3)
    print("El mayor es:", mayor)

    opcion = input("¿Quieres probar con otros números? (si/no): ")
    if opcion.lower() != "si":
        print("Gracias por usar el programa :)")
        break



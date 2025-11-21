print("Menú de la calculadora:")


print("1. Sumar------2. Restar------3. Multiplicar------4. Division")
while True:
    opcion = input("Elige una opción (1/2/3/4): ")

    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))

    if opcion == '1':
        resultado = num1 + num2
        print("El resultado de la suma es:", resultado)
    elif opcion == '2':
        resultado = num1 - num2
        print("El resultado de la resta es:", resultado)
    elif opcion == '3':
        resultado = num1 * num2
        print("El resultado de la multiplicación es:", resultado)
    elif opcion == '4':
        if num2 != 0:
            resultado = num1 / num2
            print("El resultado de la división es:", resultado)
        else:
            print("Error: No se puede dividir entre cero.")
    else:
        print("Opción no válida. Por favor, elige una opción del 1 al 4.")

    continuar = input("¿Quieres realizar otra operación? (si/no): ")
    if continuar.lower() != 'si':
        print("Gracias por usar la calculadora. ¡Adiós!")
        break
while True:
   
    edad = int(input("Holaa, ingresa tu edad por favor: "))
   
    print("Tu edad en el 2050 será:", edad + 25)

    opcion = input("¿Quieres calcular otra edad? (si/no): ")
   
    if opcion.lower() != "si":
       
        print("Gracias por disfrutar, ¡adiós!")
        break


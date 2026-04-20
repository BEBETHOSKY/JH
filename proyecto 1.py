socios = []

while True:
    print("\nMENU:")
    print("1. Añadir nombre socio + cantidad")
    print("2. Ver la lista")
    print("3. Salir")

    opcion = input("Elija una opcion: ")

    # Validar opción numérica
    if not opcion.isdigit():
        print("Debe ingresar un numero")
        continue

    opcion = int(opcion)

    if opcion == 1:
        # Validar nombre (solo letras y espacios)
        nombre = input("Nombre del socio: ")
        while nombre.strip() == "" or not nombre.replace(" ", "").isalpha():
            print("El nombre debe contener solo letras y espacios")
            nombre = input("Nombre del socio: ")

        # Validar cantidad de clases
        cantidad_clases = input("Cantidad de clases: ")
        while not cantidad_clases.isdigit():
            print("Debe ingresar un numero")
            cantidad_clases = input("Cantidad de clases: ")

        cantidad_clases = int(cantidad_clases)

        while cantidad_clases <= 0:
            print("La cantidad debe ser positiva")
            cantidad_clases = int(input("Cantidad de clases: "))

        socios.append((nombre, cantidad_clases))
        print("Socio agregado correctamente ✔")

    elif opcion == 2:
        print("\nLista de socios:")
        if len(socios) == 0:
            print("No hay socios cargados")
        else:
            for socio in socios:
                print("Nombre:", socio[0], "| Clases:", socio[1])

    elif opcion == 3:
        print("Saliendo...")
        break

    else:
        print("Opcion invalida")
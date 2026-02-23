ingredientes = []
precios_base = []
precios_actuales = []

while True:
    print("\nMENU")
    print("1. Ingresar ingredientes")
    print("2. Calcular costos")
    print("3. Ver ingredientes ordenados")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        for i in range(5):
            print("\nIngrediente", i+1)
            nombre = input("Nombre: ")
            base = float(input("Precio base: "))
            actual = float(input("Precio actual: "))

            ingredientes.append(nombre)
            precios_base.append(base)
            precios_actuales.append(actual)

        print("Datos guardados.")

    elif opcion == "2":
        total = 0
        for i in range(len(ingredientes)):
            total += precios_actuales[i]

            aumento = ((precios_actuales[i] - precios_base[i]) / precios_base[i]) * 100

            if aumento > 20:
                print("ALERTA:", ingredientes[i], "subió más del 20%")

        venta = total * 1.35
        print("Costo total:", total)
        print("Precio sugerido:", venta)

    elif opcion == "3":
        lista = sorted(zip(ingredientes, precios_actuales), key=lambda x: x[1], reverse=True)

        print("\nOrdenados de más caro a más barato:")
        for item in lista:
            print(item[0], "-", item[1])

    elif opcion == "4":
        print("Saliendo...")
        break

    else:
        print("Opción inválida")
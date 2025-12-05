def body():
    op = False
    while op == False:
        print("\n--- MENÚ PRINCIPAL ---")
        
        list_option = [
            "Cálculo de Fibonacci",
            "Cálculo del factorial de un número",
            "Determinar si un número es primo",
            "Generar la serie de los primeros N números perfectos"
        ]

        for i, opcion in enumerate(list_option, 1):
            print(f"{i}. {opcion}")
        
        print("0. Salir")

        try:
            seleccion = int(input("Seleccione el número del ejercicio que desea ejecutar: "))
        except ValueError:
            print("⚠ Error: Debe ingresar un número entero.")
            continue

        if seleccion == 0:
            print("Saliendo del programa...")
            op = True

        elif seleccion == 1:
            opcion1_Fibonacci()

        elif seleccion == 2:
            print("Aquí irá el cálculo de factorial.")

        elif seleccion == 3:
            print("Aquí irá el verificador de número primo.")

        elif seleccion == 4:
            print("Aquí irá la serie de N números perfectos.")

        else:
            print("⚠ Opción no válida, intente de nuevo.")

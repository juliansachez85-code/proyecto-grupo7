def body():
    op = False
    while not op:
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
            print("Debe ingresar un número válido.")
            continue

        options = [opton1_Fibonacci, option2_factorial, opton3_primo, opton4_perfectos]

        if 1 <= seleccion <= len(options):
            options[seleccion - 1]()
        elif seleccion == 0:
            op = True
            print("Saliendo del programa.")
        else:
            print("Opción inválida. Por favor, intente de nuevo.")


def opton1_Fibonacci():
    print("Cálculo de Fibonacci")


def option2_factorial():
    print("Cálculo del factorial de un número")

    try:
        n = int(input("Ingrese un número entero positivo: "))
    except ValueError:
        print("Debe ingresar un número entero válido.")
        return

    if n < 0:
        print("Error: el número debe ser positivo.")
        return

    factorial = 1
    for i in range(1, n + 1):
        factorial *= i

    print(f"El factorial de {n} es: {factorial}")


def opton3_primo():
    print("Determinar si un número es primo")


def opton4_perfectos():
    print("Generar la serie de los primeros N números perfectos")


if __name__ == "__main__":
    body()
from fibonacci import Fibonacci
from primo import Primo
from perfectos import Perfectos

class Menu:
    def __init__(self):
        pass

    def body(self):
        op = False
        name = ["Jorge Valencia", "Juan Camilo Garcia Tique", "Jonathan Estiven Correa Londoño", "Julián Sánchez"]
        while not op:
            list_option = [
                "Cálculo de Fibonacci",
                "Cálculo del factorial de un número",
                "Determinar si un número es primo",
                "Generar la serie de los primeros N números perfectos"
            ]

            for j, opcion in enumerate(name, 1):
                print(f"{j}. {opcion}")
            print("\n")

            for i, opcion in enumerate(list_option, 1):
                print(f"{i}. {opcion}")
            print("0. Salir")

            try:
                seleccion = int(input("Seleccione el número del ejercicio que desea ejecutar: "))
            except ValueError:
                print("Debe ingresar un número válido.")
                continue

            options = [self.opton1_Fibonacci, self.option2_factorial, self.opton3_primo, self.opton4_perfectos]

            if 1 <= seleccion <= len(options):
                options[seleccion - 1]()
            elif seleccion == 0:
                op = True
                print("Saliendo del programa.")
            else:
                print("Opción inválida. Por favor, intente de nuevo.")


    def opton1_Fibonacci(self):
        print("Cálculo de Fibonacci")
        try:
            num = int(input("Ingrese un número entero: "))
            fibonacci_instance = Fibonacci()
            serie = fibonacci_instance.generar_serie(num)
            print(f"La serie de Fibonacci para {num} es: {serie}")
        except ValueError:
            print("Debe ingresar un número entero válido.")


    def option2_factorial(self):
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


    def opton3_primo(self):
        print("Determinar si un número es primo")
        try:
            num = int(input("Ingrese un número entero: "))
            primo_instance = Primo()
            if primo_instance.es_primo(num):
                print(f"{num} es un número primo.")
            else:
                print(f"{num} no es un número primo.")
        except ValueError:
            print("Debe ingresar un número entero válido.")


    def opton4_perfectos(self):
        print("Generar la serie de los primeros N números perfectos")
        try:
            n = int(input("Ingrese la cantidad de números perfectos que desea generar: "))
            if n <= 0:
                print("Por favor, ingrese un número entero positivo.")
                return
            perfectos_instance = Perfectos()
            serie = perfectos_instance.encontrar_perfectos(n)
            print(f"Los primeros {n} números perfectos son: {serie}")
        except ValueError:
            print("Debe ingresar un número entero válido.")

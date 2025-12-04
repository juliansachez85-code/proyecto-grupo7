elif opcion == "1":
    ejecutar_fibonacci()
def body():
    op = False
    while op == False:
        list_option = ["Cálculo de Fibonacci", 
        "Cálculo del factorial de un número",
         "Determinar si un número es primo",
         "Generar la serie de los primeros N números perfectos"]
        for i, opcion in enumerate(list_option, 1):
            print(f"{i}. {opcion}")        
        print("0. Salir")
        seleccion = int(input("Seleccione el número del ejercicio que desea ejecutar: "))

def opton1_Fibonacci():
    pass


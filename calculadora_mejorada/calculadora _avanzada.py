# calculadora.py
# Calculadora mejorada con validaciones y nuevas operaciones

print("=== CALCULADORA MEJORADA ===")
print("Operaciones disponibles:")
print("  +  Suma")
print("  -  Resta")
print("  *  Multiplicación")
print("  /  División")
print("  %  Módulo")
print("  ** Potencia")
print("  // División entera")
print("=============================\n")

try:
    numero_1 = float(input("Primer número: "))
    numero_2 = float(input("Segundo número: "))
    operacion = input("Operación (+, -, *, /, %, **, //): ")
    
    if operacion == '+':
        print("Resultado:", numero_1 + numero_2)

    elif operacion == '-':
        print("Resultado:", numero_1 - numero_2)

    elif operacion == '*':
        print("Resultado:", numero_1 * numero_2)

    elif operacion == '/':
        if numero_2 != 0:
            print("Resultado:", numero_1 / numero_2)
        else:
            print("ERROR: No se puede dividir por cero.")

    elif operacion == '%':
        if numero_2 != 0:
            print("Resultado (módulo):", numero_1 % numero_2)
        else:
            print("ERROR: Módulo entre cero no permitido.")

    elif operacion == '**':
        print("Resultado (potencia):", numero_1 ** numero_2)

    elif operacion == '//':
        if numero_2 != 0:
            print("Resultado (división entera):", numero_1 // numero_2)
        else:
            print("ERROR: División entera entre cero no permitida.")

    else:
        print("Operación no válida. Intenta nuevamente.")

except ValueError:
    print("ERROR: Debes ingresar únicamente números.")

def calcular_fibonacci(n):
    """Calcula e imprime los primeros n números de la serie de Fibonacci."""
    try:
        n_int = int(n)
        if n_int <= 0:
            return "Por favor, ingrese un número entero positivo."

        a, b = 0, 1
        serie = []
        for _ in range(n_int):
            serie.append(a)
            a, b = b, a + b

        return f"Los primeros {n_int} números de Fibonacci son: {serie}"

    except ValueError:
        return "Entrada no válida. Debe ser un número entero."0

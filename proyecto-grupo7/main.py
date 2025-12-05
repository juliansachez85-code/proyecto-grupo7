class Fibonacci:
    def __init__(self):
        pass

    def calcular_n(self, n: int) -> int:
        if n < 0:
            raise ValueError("n debe ser entero no negativo")
        if n == 0:
            return 0
        if n == 1:
            return 1

        a, b = 0, 1
        for _ in range(1, n):
            a, b = b, a + b
        return b

    def generar_serie(self, n: int):
        if n <= 0:
            raise ValueError("Debe ingresar un número entero positivo")

        a, b = 0, 1
        serie = []
        for _ in range(n):
            serie.append(a)
            a, b = b, a + b

        return serie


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
        return "Entrada no válida. Debe ser un número entero."


class Fibonacci:
    def __init__(self):
        pass

    def calcular_n(self, n: int) -> int:
        """Calcula el n-ésimo número de Fibonacci."""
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

    def generar_serie(self, n: int) -> list:
        """Genera los primeros n números de la serie de Fibonacci."""
        if n <= 0:
            return []

        a, b = 0, 1
        serie = []
        for _ in range(n):
            serie.append(a)
            a, b = b, a + b
        return serie

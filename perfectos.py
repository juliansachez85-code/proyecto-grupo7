class Perfectos:
    def encontrar_perfectos(self, n):
        perfectos = []
        num = 1
        while len(perfectos) < n:
            if self.es_perfecto(num):
                perfectos.append(num)
            num += 1
        return perfectos

    def es_perfecto(self, num):
        if num < 1:
            return False
        divisores = [1]
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisores.append(i)
                if i != num // i:
                    divisores.append(num // i)
        return sum(divisores) == num

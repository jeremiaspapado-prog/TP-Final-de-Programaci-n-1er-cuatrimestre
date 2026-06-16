def validar_rango_(n: int, minimo: int, maximo: int) -> bool:
    """Retorna True si el número está dentro del rango inclusivo."""
    return minimo <= n <= maximo

def numero_par(n: int) -> bool:
    """Determina si un número es par de forma recursiva restando 2."""
    n = abs(n)  # Convierte a positivo para evitar bucles infinitos
    if n == 0:
        return True
    if n == 1:
        return False
    return numero_par(n - 2)

def multiplo(a: int, b: int) -> bool:
    """Determina si 'a' es múltiplo de 'b' restando de forma recursiva."""
    if b == 0:
        return False
    a, b = abs(a), abs(b)
    if a == 0:
        return True
    if a < b:
        return False
    return multiplo(a - b, b)

def numeros_primos(n: int, divisor: int = None) -> bool:
    """Determina si un número es primo de forma recursiva probando divisores."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Inicializa el primer divisor impar
    if divisor is None:
        divisor = 3
        
    # Caso base: si el divisor al cuadrado supera al número, es primo
    if divisor * divisor > n:
        return True
    # Si es divisible por el divisor actual, no es primo
    if n % divisor == 0:
        return False
        
    # Llamada recursiva con el siguiente número impar
    return numeros_primos(n, divisor + 2)
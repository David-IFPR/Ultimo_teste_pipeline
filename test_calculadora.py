# calculadora.py

def test_somar(a, b):
    return a + b

def test_subtrair(a, b):
    return a - b

def test_multiplicar(a, b):
    return a * b

def test_dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero!"
    return a / b


# Apenas para brincar no terminal:

print("Calculadora Simples")
print("2 / 2 =", test_dividir(2, 2))
print("2 + 2 =", test_somar(2, 2))    
print("2 - 2 =", test_subtrair(2, 2))
print("2 * 2 =", test_multiplicar(2, 2))

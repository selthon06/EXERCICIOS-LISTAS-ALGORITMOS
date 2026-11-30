# Exercício 1: Soma Recursiva de Lista
# Escreva uma função recursiva que receba uma lista de números inteiros e
# retorne a soma de todos os seus elementos sem utilizar o comando 'sum()' nem laços 'for/while'.

# 1
print("somar")
lista = [5, 14, 30, 45]
def somar(lista):
    if not lista:
        return 0

    return lista[0] + somar(lista[1:])
print(somar(lista))


# Exercício 2: Cálculo de Potência (a^b)
# Implemente uma função recursiva 'potencia(base, expoente)' para
#  calcular a^b para expoentes inteiros >= 0 sem utilizar o operador de potência '**'.

# 2
print("potencia")
def potencia(base, expoente):
    if expoente == 0:
        return 1
    return base * potencia(base, expoente - 1)

print(potencia(4, 4))

# Exercício 3: Contagem Regressiva
# Crie uma função recursiva que receba um número inteiro N e imprima a contagem regressiva de N até 1.

# 4
print("contagem regressiva")
def regressiva(n):
    if n < 1:
        return
    print(n)
    regressiva(n - 1)
   
regressiva(5)

# Exercício 4: Algoritmo de Euclides (MDC)
# Implemente de forma recursiva o algoritmo de Euclides para calcular
# o Maior Divisor Comum (MDC) entre dois números inteiros positivos 'a' e 'b'.

# 4
print("euclides")
def euclides(a, b):
    if b == 0:
        return a
    return euclides(b, a % b)

print(euclides(10, 2))

# Funções matemáticas básicas

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Erro: Divisão por zero!"
    return a / b

def potenciacao(base, expoente):
    return base ** expoente

def raiz_quadrada(numero):
    if numero < 0:
        return "Erro: Raiz quadrada de número negativo!"
    return numero ** 0.5

# Funções trigonométricas

import math

def seno(angulo_rad):
    return math.sin(angulo_rad)

def cosseno(angulo_rad):
    return math.cos(angulo_rad)

def tangente(angulo_rad):
    return math.tan(angulo_rad)

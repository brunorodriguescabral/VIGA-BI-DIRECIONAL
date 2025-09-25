import time
import math

def timer(delay):
    print("\n")
    for i in range(delay):
        i = i - delay
        print(f"\rEncerrando/Reiniciado em: {abs(i)} segundos ", end='')
        time.sleep(1)
    print("\n")

try:
    import numpy as np
    import pandas as pd
    import openpyxl
except Exception as es:
    print(f"\n❌ Não foi possivel localizar uma das seguintes bibliotecas: \n▪ Numpy \n▪ Pandas \n▪ Openpyxl \n\nDownload de todos os arquivos ou duvidasa em: \n➡️ https://github.com/brunorodriguescabral/CONCRETO-LAJE-UNIDIRECIONAL")
    timer(120)


# Definição de Parâmetros
VALUE_PESO_PROPRIO = 25 #Valor do peso proprio em KN (Padrão = 25)
VALUE_CONTRAPISO = 21 #Peso do contrapiso em KN (Padrão = 21)
HEIGHT_CONTRAPISO = 0.07 #Altura do contrapiso em M (Padrão = 0.07)
VALUE_REVESTIMENTO = 20 #Peso do revestimento em KN (Padrão = 20)
HEIGHT_REVESTIMENTO = 0.02 #Altura do revestimento em M (Padrão = 0.02)
VALUE_CARGA_VARIAVEL = 1.5 #Valor da carga variavel em KN (Padrão = 1.5)
HEIGHT_MIN_LAJE = 12 #Valor minimo da laje
VALUE_FCK = 30 #Valor do FCK utilizado no projeto em MPA [Disponivel apenas (30, 35, 40, 45 e 50)](Padrão = 30 para litoral)
VALUE_COBRIMENTO = 3.5 #Valor do cobrimento do concreto em CM (Padrão = 3.5)
VALUE_ACO = "CA-50" #Definir o tipo do Aço [Disponivel apenas (CA-25, CA-50 e CA-60)] (Padrão = CA-50)
TIME_DELAY = 0.5 #Valor do delay entre os cálculo em Segundos (Padrão = 1)
DOBRA_ACO = True #Definir se vai ter dobra na barra ou não [Escolher entre True e False] (Padrão = True)


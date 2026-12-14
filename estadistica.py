# Módulo 2 - Cálculos básicos
# Archivo: estadistica.py
# Es el único módulo que calcula promedio, varianza y desviación.
# No importa ningún módulo propio. Los errores se avisan con ValueError.

import statistics as st  # solo se usa en el bloque de prueba, para comprobar
import numpy as np


def media(datos):
    # Promedio: suma de los datos dividida entre n
    if len(datos) < 1:
        raise ValueError("Escribe al menos 1 dato")
    return float(sum(datos) / len(datos))


def varianza(datos):
    # Resta el promedio a cada dato, eleva al cuadrado, suma y divide entre n-1
    if len(datos) < 2:
        raise ValueError("Escribe al menos 2 datos")
    promedio = media(datos)
    suma = sum((x - promedio) ** 2 for x in datos)
    return float(suma / (len(datos) - 1))


def desviacion(datos):
    # Raíz cuadrada de la varianza. Es la S
    return float(np.sqrt(varianza(datos)))


def resumen(datos):
    # Diccionario resumen: {"n": cantidad, "media": promedio, "s": desviación}
    if len(datos) < 2:
        raise ValueError("Escribe al menos 2 datos")
    return {"n": len(datos), "media": media(datos), "s": desviacion(datos)}


def error_estandar(s, n):
    # S dividida entre la raíz cuadrada de n
    if n < 1:
        raise ValueError("n debe ser al menos 1")
    return float(s / np.sqrt(n))


def grados_libertad(n):
    # n - 1
    if n < 1:
        raise ValueError("n debe ser al menos 1")
    return int(n - 1)


def desviacion_combinada(r1, r2):
    # Sp = raíz de ((n1-1) por s1^2 + (n2-1) por s2^2) dividido entre (n1+n2-2)
    if r1["n"] < 2 or r2["n"] < 2:
        raise ValueError("Cada grupo debe tener al menos 2 datos")
    numerador = (r1["n"] - 1) * r1["s"] ** 2 + (r2["n"] - 1) * r2["s"] ** 2
    return float(np.sqrt(numerador / (r1["n"] + r2["n"] - 2)))


def diferencias(antes, despues):
    # Para cada posición, antes menos después. Se usa en datos pareados
    if len(antes) != len(despues):
        raise ValueError("Antes y después deben tener la misma cantidad de datos")
    return [float(a - d) for a, d in zip(antes, despues)]


# ---------- Bloque de prueba ----------

if __name__ == "__main__":
    datos = [12, 15, 11, 14, 13, 16]
    print(media(datos))                  # debe salir 13.5
    print(varianza(datos))               # debe salir 3.5
    print(desviacion(datos))             # debe salir 1.8708...
    print(resumen(datos))                # {'n': 6, 'media': 13.5, 's': 1.8708...}
    print(error_estandar(1.8708, 6))     # debe salir 0.7638...
    print(grados_libertad(6))            # debe salir 5
    print(diferencias([5, 6], [3, 4]))   # debe salir [2.0, 2.0]
    print(desviacion_combinada({"n": 6, "media": 13.5, "s": 1.8708},
                               {"n": 7, "media": 10.4286, "s": 1.7182}))  # 1.7892...
    # Comparación con el módulo statistics de Python
    print(media(datos) == st.mean(datos))
    print(abs(desviacion(datos) - st.stdev(datos)) < 1e-12)
